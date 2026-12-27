---
title: "Dòng Hamilton và móc Poisson"
source: content/G16-symplectic-geometry/03-hamiltonian-flows/index.md
source_hash: "20e5f5bf"
translator: agent
reviewed_by: ""
---

Lấy một tờ giấy hình vuông có các cạnh đối diện dán vào nhau, tức là một mặt xuyến phẳng. Đẩy cả tờ giấy sang phải một phần ba chiều rộng của nó. Không diện tích nào thay đổi, và không điểm nào ở lại chỗ cũ. Bây giờ cho một hàm chảy trên tờ giấy, theo phương trình Hamilton, trong một đơn vị thời gian. Lại không diện tích nào thay đổi, nhưng các điểm tới hạn của hàm đứng yên. @fig:hflw-torus-maps cho thấy cả hai ánh xạ. Liệu phép đẩy cũng có thể là dòng của một hàm, nếu ta chọn hàm cho khéo và để nó thay đổi theo thời gian?

::: figure fig:hflw-torus-maps {fig=g16-hflw-torus-maps width=0.95}
Hai ánh xạ của mặt xuyến giữ nguyên diện tích, vẽ trên hình vuông có các cạnh đối diện dán vào nhau. Hình vẽ ảnh của cùng một lưới. (a) Phép tịnh tiến theo $(\frac13, 0)$. Dải $0 \le x \le \frac18$ và ảnh của nó được tô nền, và không điểm nào bất động. (b) Ánh xạ sau thời gian $1$ trong dòng của $H = \varepsilon(\cos 2\pi x + \cos 2\pi y)$ với $\varepsilon = 0.025$. Các chấm là bốn điểm bất động của nó.
:::

Câu trả lời là không, và chương này nêu lý do. @sec:hflw-opening so sánh hai ánh xạ. @sec:hflw-fields tìm ra sự khác nhau giữa các trường giữ nguyên dạng và các trường của các hàm. Đó là đối đồng điều bậc một của đa tạp. @sec:hflw-time cho hàm phụ thuộc vào thời gian, và chỉ ra rằng các ánh xạ ở cuối những dòng như vậy tạo thành một nhóm. @sec:hflw-flux đo xem một phép đẳng luân đẩy bao nhiêu diện tích qua một vòng, và trả lời câu hỏi trên. @sec:hflw-bracket nghiên cứu móc của các hàm, và @sec:hflw-levels nghiên cứu các quỹ đạo trên một mức năng lượng. @sec:hflw-poisson giữ lại móc và bỏ đi dạng. @sec:hflw-extension cho thấy một chuyển động của một mảnh nhỏ mở rộng thành một chuyển động của cả đa tạp như thế nào.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định xem một trường giữ nguyên dạng có đến từ một hàm hay không;
- tìm hàm của một tích, của một nghịch đảo và của một liên hợp của các dòng Hamilton;
- tính thông lượng của một phép đẳng luân như một diện tích quét được, và dùng nó để chứng tỏ rằng một ánh xạ không phải là Hamilton;
- tính với các móc, và nói xem $\{f, g\} = 0$ có nghĩa gì đối với các dòng;
- mô tả các quỹ đạo trên một mức năng lượng mà không cần hàm xác định mức đó;
- viết phương trình Euler của một vật rắn bằng một móc trên $\mathbb{R}^3$, và phác họa các quỹ đạo của nó;
- mở rộng một chuyển động symplectic của một tập compact thành một dòng Hamilton có giá compact.

## Kiến thức cần có

Từ @sec:darb-moser ta dùng dòng của một trường phụ thuộc vào thời gian và đạo hàm của một phép kéo lùi dọc theo dòng đó (@lem:darb-time-derivative). Từ @sec:slin-topology ta dùng sự kiện $\operatorname{Sp}(2n)$ liên thông (@thm:slin-pi1). Từ G4 ta dùng móc của các trường (@def:vff-lie-bracket), công thức Cartan (@thm:dfm-cartan), định lý Stokes (@thm:stk-stokes) và nhóm $H^1(M)$ gồm các $1$-dạng đóng modulo các dạng khớp (@def:drc-de-rham-group). Từ C8 ta dùng [[poisson-bracket|móc Poisson]] (@def:cano-poisson-bracket) và phương trình Euler (@thm:rigb-euler-equations).

Các dấu không thay đổi. Trường của $H$ được cho bởi $\omega(X_H, \cdot) = dH$, nên $q' = \partial H/\partial p$ và $p' = -\partial H/\partial q$ trên $\mathbb{R}^{2n}$. Móc là $\{f, g\} = \omega(X_f, X_g) = X_g f$. Móc của các trường là $[X, Y]f = X(Yf) - Y(Xf)$. Mặt xuyến là $T^m = \mathbb{R}^m/\mathbb{Z}^m$, và $T^{2n}$ có dạng mà $\omega_0$ cho. Ma trận $J_0$ là phép nhân với $i$ trên $z = q + ip$, nên $X_H = -J_0\nabla H$.
