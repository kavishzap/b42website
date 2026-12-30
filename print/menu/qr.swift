// Prints a QR code as rows of 0 and 1:  swift qr.swift https://b42mauritius.com
import CoreImage
import Foundation
let f = CIFilter(name: "CIQRCodeGenerator")!
f.setValue(CommandLine.arguments[1].data(using: .utf8)!, forKey: "inputMessage")
f.setValue("Q", forKey: "inputCorrectionLevel")
let im = f.outputImage!, w = Int(im.extent.width), h = Int(im.extent.height)
var px = [UInt8](repeating: 0, count: w * h * 4)
CIContext().render(im, toBitmap: &px, rowBytes: w * 4, bounds: im.extent, format: .RGBA8, colorSpace: CGColorSpaceCreateDeviceRGB())
for y in 0..<h { print((0..<w).map { px[(y * w + $0) * 4] < 128 ? "1" : "0" }.joined()) }
