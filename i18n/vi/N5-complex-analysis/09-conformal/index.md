---
title: Ánh xạ bảo giác và phép biến đổi Möbius
source: content/N5-complex-analysis/09-conformal/index.md
source_hash: "b06b8b1c"
translator: agent
reviewed_by: ""
---

Một hàm chỉnh hình có đạo hàm khác không thì bảo toàn góc. Gần một điểm $a$ nó tác động như phép nhân với $f'(a)$, phép này quay mặt phẳng và co giãn nó. Vậy hai đường cong gặp nhau tại $a$ theo một góc nào đó đi tới hai đường cong gặp nhau tại $f(a)$ theo cùng góc đó. Những ánh xạ như vậy được gọi là bảo giác, và một ánh xạ bảo giác từ một miền lên một miền khác cho phép ta chuyển một bài toán từ một miền nơi nó khó sang một miền nơi nó dễ.

@fig:conf-opening cho thấy một ánh xạ loại này đã làm thay đổi ngành kỹ thuật. Ánh xạ Joukowski $z \mapsto z + \frac1z$ biến các đường tròn tâm $0$ thành các elip. Nó biến một đường tròn đi qua $-1$ và chứa $1$ thành một đường cong đóng có một mép nhọn, tức là mặt cắt của một cánh máy bay. Dòng không khí chảy qua một đường tròn được biết dưới dạng tường minh, và ánh xạ chuyển nó thành dòng chảy qua cánh.

::: figure fig:conf-opening {fig=n5-conf-opening width=0.66 panels=2}
(a) Các đường tròn đi qua $-1$ và chứa $1$, với tâm $0.1 + 0.1i$, $0.15 + 0.2i$ và $0.05 + 0.25i$, và đường tròn đơn vị (nét đứt). (b) Ảnh của chúng qua ánh xạ Joukowski $J(z) = z + \frac1z$, ánh xạ này biến đường tròn đơn vị thành đoạn $[-2, 2]$ và ba đường tròn thành các mặt cắt cánh. Vì $J'(-1) = 0$, mỗi mặt cắt có một mép nhọn tại $J(-1) = -2$.
:::

Các ánh xạ bảo giác đơn giản nhất của mặt phẳng mở rộng là các phép biến đổi Möbius $z \mapsto \frac{az + b}{cz + d}$. Chúng tạo thành một họ đóng với phép hợp thành và phép lấy nghịch đảo, và chúng tương ứng với các ma trận $2 \times 2$. Chúng biến các đường tròn và đường thẳng thành các đường tròn và đường thẳng, và có một phép như vậy gửi ba điểm bất kỳ tới ba điểm bất kỳ. Với chúng ta tìm được mọi ánh xạ bảo giác từ đĩa lên chính nó, và bổ đề Schwarz chứng tỏ rằng không còn ánh xạ nào khác. Bổ đề này cũng cho một khoảng cách trên đĩa mà không ánh xạ chỉnh hình nào từ đĩa vào chính nó có thể làm tăng.

Nửa sau của chương là một danh mục. Các lũy thừa, hàm mũ, hàm sin và ánh xạ Joukowski biến các hình quạt, các dải và các nửa dải thành các nửa mặt phẳng và các đĩa. Công thức Schwarz-Christoffel ánh xạ nửa mặt phẳng lên các đa giác, và một chương trình tính ánh xạ lên một hình chữ nhật. Mục cuối cùng chuyển các hàm điều hòa và bài toán Dirichlet từ một miền sang một miền khác.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định một ánh xạ là bảo giác ở đâu, và giải thích tại sao một ánh xạ chỉnh hình với $f'(a) \ne 0$ bảo toàn góc;
- tính toán với các phép biến đổi Möbius như các ma trận, tìm ánh xạ gửi ba điểm tới ba điểm, và dùng tỉ số kép và các điểm đối xứng;
- viết ra các ánh xạ bảo giác từ đĩa và từ nửa mặt phẳng lên chính chúng, và chứng minh bổ đề Schwarz và bổ đề Schwarz-Pick;
- phân loại một ánh xạ Möbius theo vết của nó, và mô tả các lần lặp của nó;
- xây dựng các ánh xạ bảo giác của các hình quạt, các dải, các nửa đĩa và các đa giác, và dùng chúng để giải các bài toán Dirichlet.

## Kiến thức cần có

Từ Chương 1 bạn cần [[extended-complex-plane|mặt phẳng phức mở rộng]] và [[riemann-sphere|mặt cầu Riemann]] (@def:hol-extended-plane, @thm:hol-stereographic-circles), các phương trình Cauchy-Riemann (@thm:hol-cauchy-riemann) và các đạo hàm Wirtinger (@def:hol-wirtinger). Từ Chương 2 bạn cần hàm mũ, lôgarit và lũy thừa (@prop:cps-exp-strip, @def:cps-principal-log, @def:cps-power). Từ Chương 4 bạn cần nguyên lý môđun cực đại (@thm:cif-maximum-modulus, @cor:cif-maximum-boundary) và chuỗi lũy thừa của hàm chỉnh hình (@thm:cif-analytic). Từ N2 bạn cần [[jacobian-matrix|ma trận Jacobi]], định lý hàm ngược (@thm:inverse-function) và [[harmonic-function|hàm điều hòa]] (@def:harmonic). Từ A1 bạn cần các ma trận $2 \times 2$, tích của chúng và [[determinant|định thức]].
