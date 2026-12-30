import Foundation
import CoreGraphics
let a = CommandLine.arguments
let src = CGPDFDocument(URL(fileURLWithPath: a[1]) as CFURL)!
precondition(src.numberOfPages == 4)
let s = src.page(at: 1)!.getBoxRect(.mediaBox)
var box = CGRect(x: 0, y: 0, width: s.width * 2, height: s.height)
let c = CGContext(URL(fileURLWithPath: a[2]) as CFURL, mediaBox: &box, nil)!
for pair in [[4, 1], [2, 3]] {
  c.beginPDFPage(nil)
  for (i, n) in pair.enumerated() {
    c.saveGState(); c.translateBy(x: CGFloat(i) * s.width, y: 0); c.clip(to: s); c.drawPDFPage(src.page(at: n)!); c.restoreGState()
  }
  c.endPDFPage()
}
c.closePDF(); print("A3", box.width, box.height)
