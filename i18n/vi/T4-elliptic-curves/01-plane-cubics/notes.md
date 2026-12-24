---
title: Ghi chú
source: content/T4-elliptic-curves/01-plane-cubics/notes.md
source_hash: "8338029e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ấn bản năm 1621 của Bachet [@bachet1621] giúp người ta đọc được Arithmetica bằng tiếng Latin, và phần bình chú của nó đưa ra một quy tắc nhân đôi một điểm hữu tỉ của $y^2 = x^3 + c$. Trong ngôn ngữ của chương này, quy tắc đó là tiếp tuyến của @prop:cubc-fermat-tangent, và công thức $x' = (x^4 - 8cx)/(4y^2)$ của @exr:cubc-fermat-tangent đến nay vẫn được gọi là công thức nhân đôi của Bachet.

Fermat đọc ấn bản của Bachet và ghi các nhận xét của mình vào lề sách. Ông dùng tiếp tuyến và dây cung để tạo ra nghiệm mới từ nghiệm cũ, và ông khẳng định rằng $25 + 2 = 27$ là nghiệm nguyên duy nhất của bài toán. Phương pháp tiếp tuyến của ông cho đường cong xuất hiện trong các bài viết được tập hợp sau khi ông mất [@fermat1679]. Weil theo dấu phương pháp này qua các bức thư của Fermat và công trình của Euler [@weil1984, Chapter II]. Euler đưa ra một lập luận cho khẳng định của Fermat về $y^2 = x^3 - 2$, dùng các số $a + b\sqrt{-2}$, và T1 đã chứng minh khẳng định đó bằng cùng ý tưởng (@prop:dio-mordell-minus-two).

Cuốn *Enumeratio linearum tertii ordinis* của Newton, in cùng cuốn Opticks năm 1704 [@newton1704], phân loại các đường bậc ba phẳng thực. Ông đưa mỗi đường bậc ba về một trong vài dạng, một trong số đó là $y^2 = ax^3 + bx^2 + cx + d$, và đếm được 72 loài. Ông cũng thấy rằng mọi đường bậc ba là một phép chiếu của một trong năm parabol phân kỳ. Năm hình dạng của @exr:cubc-newton là của ông.

Bài báo dài năm 1901 của Poincaré về số học của các đường cong đại số [@poincare1901] biến quy tắc dây cung và tiếp tuyến thành một cấu trúc. Ông nghiên cứu các điểm hữu tỉ của một đường bậc ba như một tập đóng đối với quy tắc này, và hỏi số điểm nhỏ nhất mà từ đó sinh ra mọi điểm khác. Hạng ở Chương 4 là số phần tử sinh của phần tự do. Năm 1922, Mordell chứng minh rằng hữu hạn điểm là đủ.

## Đi tiếp từ đây

Chương 2 chứng minh rằng quy tắc dây cung và tiếp tuyến biến các điểm của một đường bậc ba Weierstrass không kỳ dị thành một nhóm abel, với $O$ là phần tử không. Chứng minh tính kết hợp dùng chín điểm mà tại đó hai đường bậc ba cắt nhau, tức là trường hợp $d = e = 3$ của @rem:cubc-bezout. Một đường bậc ba Weierstrass không kỳ dị, cùng với điểm $O$ của nó, là một [[elliptic-curve|đường cong eliptic]], và trên $\mathbb{C}$ nó là xuyến phức của N5. Chương 4 đo tốc độ tăng của các mẫu số trong @exr:cubc-chord-sequence bằng độ cao của một điểm.

Định lý Bézout tổng quát và giống của một đường cong thuộc về hình học đại số. Giống của một đường bậc ba phẳng không kỳ dị bằng 1, và đó là lý do không có đường bậc ba phẳng không kỳ dị nào hữu tỉ trên bất kỳ trường nào; bản thân đường cong $y^2 = x^3 - x$ là kỳ dị trong đặc số 2.

Trong Mathlib [@mathlib2026], `WeierstrassCurve` là một phương trình Weierstrass trên một vành, và `WeierstrassCurve.Affine.Equation` nói rằng một điểm nằm trên nó. `WeierstrassCurve.Affine.Nonsingular` và `WeierstrassCurve.Affine.nonsingular_iff` là phép kiểm tra gradient của @thm:cubc-singular-test. Các công thức của @sec:cubc-chord-tangent là `WeierstrassCurve.Affine.slope`, `WeierstrassCurve.Affine.addX` và `WeierstrassCurve.Affine.negY`. Dạng xạ ảnh là `WeierstrassCurve.Projective`.

## Sách khác

[@silvermantate2015, Chapter 1 and Appendix A] trình bày cùng nội dung: quy tắc dây cung và tiếp tuyến, các công thức trên đường bậc ba Weierstrass, mặt phẳng xạ ảnh và định lý Bézout kèm chứng minh. Weil [@weil1984] kể lại lịch sử từ Diophantus đến Euler, với số học của các đường bậc ba trong các bức thư của Fermat.
