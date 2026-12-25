---
title: "Nhân tử Fourier và định lý Mikhlin"
source: content/N13-harmonic-analysis/06-multipliers/index.md
source_hash: "6e9fea3e"
translator: agent
reviewed_by: ""
---

Nhân biến đổi Fourier của $f$ với một hàm bị chặn $m$, rồi biến đổi ngược lại. Kết quả $T_m f$ là một hàm trong $L^2$ mỗi khi $f$ cũng là một hàm như thế, và $\lVert T_m f \rVert_2 \le \sup |m| \, \lVert f \rVert_2$. Với $p = 2$ chỉ độ lớn của $m$ là quan trọng. @fig:hml-opening cho thấy ba hàm $m$ có môđun không quá $1$: dấu của $\xi$, sóng $e^{i\xi^2}$, và hàm chỉ thị của một hình tròn.

::: figure fig:hml-opening {fig=n13-hml-opening width=0.95}
Ba ký hiệu có môđun không quá $1$. Trái: $\operatorname{sgn} \xi$ trên đường thẳng. Giữa: phần thực của $e^{i\xi^2}$, và phần ảo của nó (nét đứt). Phải: hàm chỉ thị của hình tròn đơn vị trong mặt phẳng.
:::

Lấy $1 < p < \infty$ và $p \ne 2$. Ký hiệu thứ nhất cho một toán tử bị chặn trên $L^p$, vì nó là $i$ lần ký hiệu của biến đổi Hilbert. Ký hiệu thứ hai thì không, dù nó trơn và có môđun $1$. Nó dời phần của $f$ có các tần số gần $\xi$ đi một khoảng cách tăng theo $|\xi|$, nên nó trải một hàm hẹp ra trên một khoảng dài. Ký hiệu thứ ba trông vô hại, nhưng mọi công cụ của chương này đều bất lực trước nó. Toán tử của nó cũng không bị chặn, và chứng minh cần các tập của Chương 12.

Vậy câu hỏi là những tính chất nào của $m$ quyết định việc $T_m$ có bị chặn trên $L^p$ hay không. Câu trả lời của chương này so sánh $m$ trên các quãng tám $2^j \le |\xi| < 2^{j+1}$. Nếu độ thay đổi của $m$ trên mỗi quãng tám bị chặn bởi cùng một hằng số, thì $T_m$ bị chặn. Các ký hiệu đến từ phương trình Laplace có tính chất này, còn các ký hiệu của phương trình truyền nhiệt có nó theo từng biến riêng. Vậy ta được các cận trong $L^p$ cho đạo hàm của các nghiệm.

## Mục tiêu

Sau chương này bạn có thể:

- tính toán với đại số các nhân tử $L^p$, và tìm chuẩn của những nhân tử đơn giản;
- viết các nửa đường thẳng, các khoảng và các đa giác theo biến đổi Hilbert, với các cận không phụ thuộc vào kích thước của chúng;
- chứng minh định lý của Marcinkiewicz cho các ký hiệu có biến phân bị chặn trên mỗi quãng tám;
- chứng minh định lý của Mikhlin và Hörmander, và nói định lý đó cần bao nhiêu đạo hàm;
- chứng minh rằng việc có $k$ đạo hàm trong $L^p$ tương đương với $(I - \Delta)^{k/2} u \in L^p$, sai khác một phép đổi tỉ lệ;
- xử lý các ký hiệu đổi tỉ lệ khác nhau theo từng biến, như ký hiệu của toán tử nhiệt;
- đi từ đường thẳng sang chuỗi Fourier, và chặn các tổng riêng trên các hình vuông;
- tính các cận dưới cho chuẩn của một nhân tử.

## Kiến thức cần có

Từ N8 bạn cần các nhân tử trên $L^2$ (@def:fpde-multiplier), định lý Plancherel (@thm:plch-plancherel) và các phân bố ôn hòa (@def:tdis-tempered). Từ Chương 2 bạn cần @thm:hip-riesz-thorin và @lem:hip-converse, và từ Chương 3 biến đổi Hilbert trên $L^p$ (@thm:hht-riesz). @sec:hml-mikhlin dùng @thm:hcz-weak và các mảnh trơn của @eq:hlp-telescope. @sec:hml-marcinkiewicz và @sec:hml-product dùng các mảnh cắt sắc của @thm:hlp-sharp và bất đẳng thức Khinchin (@thm:hlp-khinchin).

Các hàm nhận giá trị phức. Ta gọi $m$ là ký hiệu của $T_m$. Số $N_p$ là chuẩn của biến đổi Hilbert trên $L^p(\mathbb{R})$, và $M_b f(x) = e^{2\pi i b \cdot x} f(x)$. Hình xuyến là $\mathbb{T}^n = \mathbb{R}^n / \mathbb{Z}^n$, và $e_k(x) = e^{2\pi i k \cdot x}$ với $k \in \mathbb{Z}^n$. Một hằng số $C$ có thể thay đổi từ dòng này sang dòng khác.
