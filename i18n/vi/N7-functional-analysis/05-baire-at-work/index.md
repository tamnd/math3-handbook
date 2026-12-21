---
title: "Phạm trù Baire trong thực hành: bị chặn đều, ánh xạ mở và đồ thị đóng"
source: content/N7-functional-analysis/05-baire-at-work/index.md
source_hash: "c3e1ccfd"
translator: agent
reviewed_by: ""
---

Cho $T_k f = k \big( f(1/k) - f(0) \big)$, hệ số góc của cát tuyến của $f$ trên $[0, 1/k]$. Với một đa thức $p$, $T_k p$ dần tới $p'(0)$, nên các số $T_k p$ bị chặn. Với $f(x) = \sqrt{x}$ thì không: $T_k f = \sqrt{k}$. @fig:omap-opening minh họa cả hai trường hợp. Trên các đa thức với chuẩn sup, mỗi $T_k$ bị chặn và họ này bị chặn tại mỗi điểm, nhưng các chuẩn tăng lên. Trên không gian đầy đủ $C[0, 1]$ điều này không thể xảy ra, và một hàm như $\sqrt{x}$ phải xuất hiện.

::: figure fig:omap-opening {fig=n7-omap-opening width=0.95}
Trái: $\sqrt{x}$ và các cát tuyến của nó trên $[0, 1]$, $[0, \frac14]$ và $[0, \frac1{16}]$, với các hệ số góc $1$, $2$ và $4$. Phải: các hệ số góc $T_k \sqrt{x} = \sqrt{k}$ tăng lên, trong khi $T_k p = 1 - 1/k$ với $p(x) = x - x^2$ dần tới $p'(0) = 1$.
:::

N3 đã chứng minh định lý Baire và nguyên lý bị chặn đều. Chương này áp dụng chúng cho các không gian Banach, nơi chúng cho ba định lý về các toán tử bị chặn. Định lý Banach-Steinhaus cho biết khi nào các toán tử hội tụ tại mỗi điểm. Định lý ánh xạ mở chỉ ra rằng một toán tử bị chặn và toàn ánh lên một không gian Banach biến các tập mở thành các tập mở, nên một song ánh bị chặn có nghịch đảo bị chặn. Định lý đồ thị đóng chứng minh rằng một toán tử bị chặn từ một điều kiện yếu hơn trên đồ thị của nó.

## Mục tiêu

Sau chương này, bạn có thể:

- dựa vào các chuẩn để quyết định một dãy toán tử có hội tụ tại mỗi điểm hay không, như với các công thức cầu phương và các tổng riêng Fourier;
- chứng minh định lý ánh xạ mở bằng định lý Baire và phép xấp xỉ liên tiếp;
- dùng định lý toán tử ngược bị chặn để so sánh các chuẩn đầy đủ và để chỉ ra rằng một ánh xạ không là toàn ánh;
- chỉ ra rằng một toán tử bị chặn bằng định lý đồ thị đóng, và nhận ra các toán tử đóng không bị chặn;
- tìm một phép chiếu bị chặn lên một không gian con có bù;
- giải một phương trình tích phân phi tuyến bằng phương pháp Newton, với một đạo hàm mà ta chỉ biết là một song ánh.

## Kiến thức cần có

Từ N3 bạn cần định lý Baire (@thm:baire-category, @cor:baire-category) và nguyên lý bị chặn đều (@thm:baire-uniform-boundedness). Bạn cũng cần định lý Weierstrass (@thm:sw-weierstrass), cùng định lý hàm ngược và phương pháp Newton trong không gian Banach (@thm:bder-inverse-function, @thm:bder-newton). Từ Chương 1 bạn cần không gian thương và các không gian con có bù (@def:bsp-quotient-norm, @def:bsp-complemented). Từ Chương 2 bạn cần các phép chiếu trực giao (@prop:hilb-projection-operator). Từ Chương 3 bạn cần không gian đối ngẫu và toán tử Volterra (@def:bop-dual, @def:bop-volterra), và từ Chương 4 bạn cần song đối ngẫu (@def:hahn-bidual).

Các vô hướng là số thực. Mọi toán tử đều tuyến tính, và một toán tử trên một không gian định chuẩn là bị chặn, trừ khi văn bản cho nó một miền xác định.
