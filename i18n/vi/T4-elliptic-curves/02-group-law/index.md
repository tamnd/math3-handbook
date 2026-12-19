---
title: Luật nhóm và phương trình Weierstrass
source: content/T4-elliptic-curves/02-group-law/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Chương 1 kẻ một đường thẳng qua hai điểm của một đường bậc ba và tìm ra điểm thứ ba (@thm:cubc-rational-third). Trên $y^2 = x^3 - 2$, tiếp tuyến tại $P = (3, 5)$ cắt đường cong thêm một lần tại $(129/100, 383/1000)$ (@prop:cubc-fermat-tangent), và đường thẳng qua $P$ và điểm này chính là tiếp tuyến đó. Một bước thứ hai cho nhiều hơn: lấy đối xứng qua trục $x$ để được $2P$, và đường thẳng qua $P$ và $2P$ cho một điểm hữu tỉ mới (@fig:glaw-opening).

::: figure fig:glaw-opening {fig=t4-glaw-opening width=0.95}
Luật nhóm trên $y^2 = x^3 - 2$. Bên trái: dây cung qua $P = (3, 5)$ và $Q = 2P$ cắt đường cong lần thứ ba tại $P * Q$, và đường thẳng đứng qua điểm đó cho $P + Q = 3P$, với $x = 164323/29241$. Bên phải: tiếp tuyến tại $P$ cắt đường cong tại $P * P$, và điểm đối xứng của nó là $2P = (129/100, -383/1000)$.
:::

Chương này chứng minh rằng quy tắc “lấy điểm thứ ba, rồi lấy đối xứng” biến tập các điểm của đường cong thành một nhóm abel, với điểm ở vô cực $O$ là phần tử không. Tính kết hợp là phần khó, và nó dựa trên định lý của Cayley và Bacharach về chín điểm mà tại đó hai đường bậc ba cắt nhau.

Sau đó luật nhóm có các công thức mà máy tính có thể chạy trên mọi trường. Với đặc số 2 và 3, chương này xây dựng phương trình Weierstrass tổng quát, cùng với biệt thức $\Delta$ và bất biến j của nó.

Thuật toán của Nagell biến đường bậc ba Fermat $x^3 + y^3 = z^3$ thành $y^2 = x^3 - 432$. Trên $\mathbb{R}$ nhóm là một đường tròn hoặc hai đường tròn, trên $\mathbb{C}$ là một xuyến, và trên $\mathbb{F}_5$ đường cong $y^2 = x^3 + x + 1$ có một nhóm cyclic gồm chín điểm.

## Mục tiêu

Sau chương này, bạn có thể:

- cộng hai điểm và nhân đôi một điểm, bằng hình vẽ và bằng công thức;
- chứng minh rằng các điểm của một đường cong eliptic tạo thành một nhóm abel;
- phát biểu định lý Cayley-Bacharach và chứng minh nó cho chín điểm ở vị trí tổng quát;
- tính biệt thức và bất biến j của một phương trình Weierstrass;
- đưa một phương trình Weierstrass về dạng rút gọn, và quyết định khi nào hai đường cong đẳng cấu;
- đưa một đường bậc ba có một điểm uốn hữu tỉ về dạng Weierstrass;
- mô tả $E(\mathbb{R})$ và $E(\mathbb{C})$, và tính $E(\mathbb{F}_p)$ với một số nguyên tố $p$ nhỏ.

## Kiến thức cần có

Từ Chương 1 bạn cần mặt phẳng xạ ảnh (@def:cubc-projective-plane), các đường bậc ba không kỳ dị (@prop:cubc-weierstrass-smooth), sự kiện một đường thẳng cắt một đường bậc ba tại ba điểm (@thm:cubc-line-cubic), và quy tắc dây cung và tiếp tuyến (@def:cubc-chord-tangent). Từ A3 bạn cần [[abelian-group|nhóm abel]], [[cyclic-group|nhóm cyclic]] và @thm:fab-structure. Từ A5 bạn cần [[finite-field|trường hữu hạn]] (@thm:ffld-existence) và [[polynomial-discriminant|biệt thức của đa thức]] (@def:cgal-discriminant). Từ N5 bạn cần [[elliptic-curve|đường cong eliptic]] $y^2 = 4x^3 - g_2x - g_3$ trên $\mathbb{C}$ (@def:ell-elliptic-curve), định lý cộng của nó (@thm:ell-addition), và [[complex-torus|xuyến phức]] $\mathbb{C}/\Lambda$.
