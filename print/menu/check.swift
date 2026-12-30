// Reads the QR codes and the text of a PDF:  swift check.swift menu.pdf
import PDFKit
import Vision
let d = PDFDocument(url: URL(fileURLWithPath: CommandLine.arguments[1]))!
for i in 0..<d.pageCount {
  let p = d.page(at: i)!, b = p.bounds(for: .mediaBox)
  print("=== page \(i + 1) \(Int(b.width))x\(Int(b.height))")
  let c = CGContext(data: nil, width: Int(b.width * 2), height: Int(b.height * 2), bitsPerComponent: 8, bytesPerRow: 0, space: CGColorSpaceCreateDeviceRGB(), bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue)!
  c.setFillColor(.white); c.fill(CGRect(x: 0, y: 0, width: b.width * 2, height: b.height * 2)); c.scaleBy(x: 2, y: 2); p.draw(with: .mediaBox, to: c)
  let r = VNDetectBarcodesRequest(); try? VNImageRequestHandler(cgImage: c.makeImage()!).perform([r])
  for q in r.results ?? [] { print("QR:", q.payloadStringValue ?? "?") }
  print(p.string ?? "")
}
