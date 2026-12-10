// Author: Claude Opus 5.5 Medium
// Date: 10-December-2026
// PURPOSE: Records one app's window to a movie file with ScreenCaptureKit, even while other windows cover it, so a
//          review or store recording of the Mac game never shows the rest of the screen. Made for App Review's request
//          for a screen recording of Breakdown on a real Mac (docs/10-Dec-2026-app-review-reply.md).
//          Usage: swift scripts/record-window.swift <bundle id> <output.mov> <seconds>
//          It waits up to 30 seconds for the app's first on-screen window, so it can be started before the app is
//          opened and the recording then begins at launch. Needs the Screen Recording permission for the terminal.
// SRP/DRY check: Pass - the only window recorder; scripts/store-shots-mac.sh takes stills, not movies.
import Foundation
import ScreenCaptureKit
import AVFoundation
import AppKit

// ScreenCaptureKit needs the window server connection an app has; a bare command-line tool must make one first.
_ = NSApplication.shared

let args = CommandLine.arguments
guard args.count == 4, let seconds = Double(args[3]) else {
    print("usage: swift record-window.swift <bundle id> <output.mov> <seconds>"); exit(2)
}
let bundleID = args[1]
let output = URL(fileURLWithPath: args[2])
try? FileManager.default.removeItem(at: output)

final class Recorder: NSObject, SCStreamDelegate, SCRecordingOutputDelegate {
    var stream: SCStream?
    func stream(_ stream: SCStream, didStopWithError error: Error) { print("stopped: \(error)"); exit(1) }
    func recordingOutputDidFinishRecording(_ recordingOutput: SCRecordingOutput) { print("saved \(output.path)"); exit(0) }
    func recordingOutput(_ recordingOutput: SCRecordingOutput, didFailWithError error: Error) { print("failed: \(error)"); exit(1) }
}
let recorder = Recorder()

Task { do {
    // Wait for the app's main window: the biggest on-screen window it owns (its title bar and content together).
    var window: SCWindow?
    for _ in 0..<60 {
        let content = try await SCShareableContent.excludingDesktopWindows(true, onScreenWindowsOnly: false)
        window = content.windows
            .filter { $0.owningApplication?.bundleIdentifier == bundleID && $0.frame.width > 400 && $0.windowLayer == 0 }
            .max { $0.frame.width * $0.frame.height < $1.frame.width * $1.frame.height }
        if window != nil { break }
        try await Task.sleep(nanoseconds: 500_000_000)
    }
    guard let window else { print("no window for \(bundleID)"); exit(1) }

    // Record the window alone at the display's full pixel density (Retina screens give twice the points).
    let filter = SCContentFilter(desktopIndependentWindow: window)
    let config = SCStreamConfiguration()
    let scale = CGFloat(filter.pointPixelScale)
    config.width = Int(window.frame.width * scale)
    config.height = Int(window.frame.height * scale)
    config.minimumFrameInterval = CMTime(value: 1, timescale: 60)
    config.showsCursor = true
    config.capturesAudio = false

    let stream = SCStream(filter: filter, configuration: config, delegate: recorder)
    let recConfig = SCRecordingOutputConfiguration()
    recConfig.outputURL = output
    recConfig.outputFileType = .mov
    recConfig.videoCodecType = .h264
    let recording = SCRecordingOutput(configuration: recConfig, delegate: recorder)
    try stream.addRecordingOutput(recording)
    try await stream.startCapture()
    recorder.stream = stream
    print("recording \(Int(window.frame.width))x\(Int(window.frame.height)) for \(Int(seconds)) s")

    try await Task.sleep(nanoseconds: UInt64(seconds * 1_000_000_000))
    // Stopping the stream finishes the file; the delegate exits once it is written.
    try await stream.stopCapture()
    try await Task.sleep(nanoseconds: 5_000_000_000)
    print("saved \(output.path)"); exit(0)
} catch { print("error: \(error)"); exit(1) } }
RunLoop.main.run()
