// Author: Claude Opus 5.5 Medium
// Date: 12-December-2026
// PURPOSE: Draws the caption overlays for the App Store preview video (scripts/store-video-cut.sh lays them over the
//          clips). One transparent 886 x 1920 PNG per caption and language: a dark band fading down from the top of the
//          frame (it covers the status bar and the screen's own header), the short teal rule the screenshots carry, and
//          the caption in the screenshots' headline face (the system serif, semibold, white). The preview autoplays
//          without sound, so the captions say what each beat shows. The text is the screenshots' own translated captions
//          (store/screenshots/captions/<language>.json), so the video needs no new translations.
//          Usage: swift store/screenshots/video-captions.swift <output folder> <language> <caption key> [key ...]
//          Writes <output folder>/<language>/<caption key>.png.
// SRP/DRY check: Pass - overlays only; the cut is store-video-cut.sh. The caption text comes from the screenshots'
//          caption files, not copied here. The face matches compose.swift's headlineFont (kept short here rather than
//          shared, since each script runs alone through `swift`).
import AppKit
import CoreText

let W: CGFloat = 886, H: CGFloat = 1920
let args = Array(CommandLine.arguments.dropFirst())
guard args.count >= 3 else { print("usage: video-captions.swift <out> <lang> <key>..."); exit(1) }
let outRoot = args[0], lang = args[1], keys = Array(args.dropFirst(2))
let here = URL(fileURLWithPath: CommandLine.arguments[0]).deletingLastPathComponent()
let captionFile = here.appendingPathComponent("captions/\(lang).json")
guard let data = try? Data(contentsOf: captionFile),
      let captions = try? JSONSerialization.jsonObject(with: data) as? [String: String] else {
    print("No captions at \(captionFile.path)"); exit(1)
}
// Fonts resolve reliably in a script only once the shared application exists.
_ = NSApplication.shared
let rtl = lang == "ar"

func font(_ size: CGFloat) -> NSFont {
    let base = NSFont.systemFont(ofSize: size, weight: .semibold)
    if let serif = base.fontDescriptor.withDesign(.serif), let f = NSFont(descriptor: serif, size: size) { return f }
    return base
}

func text(_ s: String, _ size: CGFloat) -> NSAttributedString {
    let para = NSMutableParagraphStyle()
    para.alignment = .center
    para.lineBreakMode = .byWordWrapping
    para.lineHeightMultiple = 0.98
    para.baseWritingDirection = rtl ? .rightToLeft : .leftToRight
    let shadow = NSShadow()
    shadow.shadowColor = NSColor.black.withAlphaComponent(0.6)
    shadow.shadowBlurRadius = size * 0.2
    shadow.shadowOffset = NSSize(width: 0, height: -size * 0.04)
    // A non-breaking hyphen keeps words like "five-pin" whole on one line.
    return NSAttributedString(string: s.replacingOccurrences(of: "-", with: "\u{2011}"), attributes: [
        .font: font(size), .foregroundColor: NSColor.white, .paragraphStyle: para, .shadow: shadow])
}

func fits(_ s: NSAttributedString, width: CGFloat) -> (lines: Int, height: CGFloat) {
    let setter = CTFramesetterCreateWithAttributedString(s)
    let frame = CTFramesetterCreateFrame(setter, CFRange(), CGPath(rect: CGRect(x: 0, y: 0, width: width, height: 10_000), transform: nil), nil)
    let size = CTFramesetterSuggestFrameSizeWithConstraints(setter, CFRange(), nil, CGSize(width: width, height: 10_000), nil)
    return ((CTFrameGetLines(frame) as! [CTLine]).count, ceil(size.height))
}

let textWidth: CGFloat = 790
for key in keys {
    guard let caption = captions[key] else { print("No caption \(key) in \(lang)"); exit(1) }
    let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: Int(W), pixelsHigh: Int(H), bitsPerSample: 8,
                               samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB,
                               bytesPerRow: 0, bitsPerPixel: 0)!
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
    // The band: the screenshots' dark background, solid behind the text, fading out further down so the table shows.
    let ink = NSColor(srgbRed: 0.035, green: 0.055, blue: 0.065, alpha: 1)
    ink.setFill()
    NSRect(x: 0, y: H - 330, width: W, height: 330).fill()
    let band = NSGradient(colorsAndLocations: (ink, 0.0), (ink.withAlphaComponent(0.0), 1.0))!
    band.draw(in: NSRect(x: 0, y: H - 470, width: W, height: 140), angle: -90)
    // The caption: as large as fits in two lines, shrinking for long translations.
    var size: CGFloat = 70
    var s = text(caption, size)
    while size > 40 && (fits(s, width: textWidth).lines > 2 || fits(s, width: textWidth).height > 170) {
        size -= 2; s = text(caption, size)
    }
    let h = fits(s, width: textWidth).height
    let top: CGFloat = 118  // below the status bar's height on a phone
    s.draw(with: NSRect(x: (W - textWidth) / 2, y: H - top - h, width: textWidth, height: h),
           options: [.usesLineFragmentOrigin])
    // The short teal rule above the caption, as on the screenshots.
    NSColor(srgbRed: 0.33, green: 0.85, blue: 0.93, alpha: 1).setFill()
    NSBezierPath(roundedRect: NSRect(x: W / 2 - 30, y: H - top + 26, width: 60, height: 6), xRadius: 3, yRadius: 3).fill()
    NSGraphicsContext.restoreGraphicsState()
    let dir = URL(fileURLWithPath: outRoot).appendingPathComponent(lang)
    try? FileManager.default.createDirectory(at: dir, withIntermediateDirectories: true)
    try! rep.representation(using: .png, properties: [:])!.write(to: dir.appendingPathComponent("\(key).png"))
}
