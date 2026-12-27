---
title: "Tập giải tích"
source: content/N15-several-complex-variables/08-analytic-sets/index.md
source_hash: "10b8a102"
translator: agent
reviewed_by: ""
---

Các phương trình $w^2 = z^3$, $zw = 0$ và $x^2 = y^2z$ mô tả ba tập điểm phức. @fig:aset-three vẽ các điểm thực của chúng. Mỗi tập đều trơn tại hầu hết các điểm của nó, và mỗi tập đều có các điểm xấu: một mũi nhọn, một chỗ cắt nhau, và cả một đường thẳng nơi hai tờ gặp nhau.

::: figure fig:aset-three {fig=n15-aset-three width=1.0 panels=3}
Các điểm thực của ba tập. Bên trái: đường cong có điểm lùi $w^2 = z^3$. Ở giữa: hình chữ thập $zw = 0$. Bên phải: cái ô $x^2 = y^2z$ với $-0.6 \le z \le 1$, trong đó trục $z$ thẳng đứng. Với $z < 0$, chỉ có trục này có các điểm thực.
:::

Định lý hàm ẩn mô tả một tập không điểm ở gần một điểm mà tại đó các đạo hàm của các phương trình là độc lập tuyến tính. Ta nói được gì tại các điểm khác? Những điểm nào là điểm trơn? Tập đó cần bao nhiêu phương trình, và số chiều của nó bằng bao nhiêu?

Câu trả lời trong chương này có hai mặt. Về mặt hình học, ở gần mỗi điểm, một tập không điểm là hợp của hữu hạn mảnh, và mỗi mảnh nằm trên một tập mở của một $\mathbb{C}^d$ nào đó với hữu hạn tờ. Về mặt đại số, tập không điểm xác định một iđêan các mầm. Chương trước đã cho thấy các iđêan này có tính chất tốt, và ở đây một định lý của Rückert nói rằng iđêan và tập chứa cùng một thông tin, sai khác các lũy thừa. Kết hợp cả hai mặt, ta nghiên cứu toàn bộ tập. Mục tiêu cuối cùng là định lý Chow: trong không gian xạ ảnh, mỗi tập giải tích đều được cho bởi các đa thức.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các điểm chính quy và các thành phần bất khả quy của một tập không điểm;
- chứng minh rằng một ánh xạ chỉnh hình đơn ánh giữa các tập mở của $\mathbb{C}^n$ có ánh xạ ngược chỉnh hình;
- mô tả một mầm bất khả quy bằng các tọa độ mà trong đó mầm này là một phủ có hữu hạn tờ;
- quyết định những hàm nào bằng $0$ trên một tập không điểm, và tính số chiều của tập đó theo bốn cách;
- thác triển các hàm chỉnh hình qua các tập có số chiều nhỏ;
- tìm các phương trình đa thức của một tập trong không gian xạ ảnh từ các phép chiếu của tập đó.

## Kiến thức cần có

Chương 1: @def:hsev-submanifold, @prop:hsev-equations, @thm:hsev-equivalent, @thm:hsev-identity, @thm:hsev-inverse, @thm:hsev-maximum. Chương 2: @thm:hart-riemann, @cor:hart-connected.

Chương 7, gần như toàn bộ: @cor:wprp-families, @lem:wprp-regular, @lem:wprp-good, @thm:wprp-preparation, @thm:wprp-division, @thm:wprp-noetherian, @cor:wprp-dimension, @lem:wprp-factors, @prop:wprp-coprime, @prop:wprp-discriminant, @lem:wprp-hensel, @thm:wprp-noether, @ex:wprp-umbrella, @ex:wprp-split.

N5: @prop:argp-univalent-derivative, @prop:cif-integral-holomorphic, @thm:laur-riemann-removable. A4: @thm:noeth-hilbert-basis, @prop:pring-irreducible-over-fraction-field. A5: @thm:sepn-primitive-element, @thm:sepn-multiple-root, @thm:splf-symmetric-fundamental.

A7: @def:prsp-krull-dimension, @thm:intx-integral-criteria, @cor:intx-dimension, @prop:pdec-minimal-exists, @prop:hsam-hypersurface, @thm:hsam-dimension.

Trong chương này $n \ge 1$, và $\Omega$ là một tập mở trong $\mathbb{C}^n$. Một miền là tập mở, liên thông và khác rỗng. Các đa đĩa có tâm $0$ nếu không nêu tâm nào khác. Với một số $d$ thỏa mãn $0 \le d \le n$, ta viết $z' = (z_1, \dots, z_d)$ và $z'' = (z_{d + 1}, \dots, z_n)$. Trong Chương 7, $z'$ có $n - 1$ tọa độ. Không gian $\mathbb{C}^0$ là một điểm.

Các chương trình nằm ở `examples/N15/analytic-sets/`.
