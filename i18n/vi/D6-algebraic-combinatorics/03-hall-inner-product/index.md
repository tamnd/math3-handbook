---
title: "Các cơ sở cổ điển và tích trong Hall"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/index.md
source_hash: "76fd8ceb"
translator: agent
reviewed_by: ""
---

Chương 2 cho bốn cơ sở của vành $\Lambda$ các hàm đối xứng. Chương này đặt lên $\Lambda$ một dạng song tuyến tính, tích trong Hall, và với dạng này bốn cơ sở chia thành từng cặp. Hai cơ sở $h_\lambda$ và $m_\lambda$ đối ngẫu với nhau, còn các tổng lũy thừa $p_\lambda$ trực giao với nhau. Một chuỗi theo hai bộ biến, nhân Cauchy, chứa tất cả các sự kiện này. Dạng này cho toán tử liên hợp của mỗi phép nhân, và nó biến một bài toán đếm đồ thị thành một phép tính với các tổng lũy thừa.

::: figure fig:hinn-tables {fig=d6-hinn-tables width=0.85}
Hàng trên: bốn bảng các số nguyên $\ge 0$ có tổng theo hàng $2, 2$ và tổng theo cột $2, 1, 1$. Hàng dưới: các ma trận chuyển vị của chúng, tức là bốn bảng có tổng theo hàng $2, 1, 1$ và tổng theo cột $2, 2$. Các ô được tô màu chứa một phần tử khác $0$.
:::

## Mục tiêu

Sau chương này, bạn có thể:

- viết $h_\lambda$ và $p_\lambda$ theo cơ sở $m_\mu$, và đếm các hệ số như là các bảng và như là các ánh xạ;
- tính tích trong Hall của hai hàm đối xứng theo các cơ sở $h_\lambda$, $m_\lambda$ và $p_\lambda$;
- dùng nhân Cauchy để kiểm tra xem hai họ hàm đối xứng có phải là hai cơ sở đối ngẫu hay không;
- giải thích vì sao $\Lambda^n$ có nhiều nhất một $\mathbb{Z}$-cơ sở trực chuẩn, sai khác thứ tự và dấu;
- tính toán với các toán tử làm lệch $f^\perp$ và với một hàm theo hai bộ biến;
- đếm các đồ thị chính quy trên $n$ đỉnh có nhãn bằng một tích trong của các hàm đối xứng.

## Kiến thức cần có

Từ Chương 2, bạn cần vành $\Lambda$ (@def:symf-ring), các cơ sở $m_\lambda$, $e_\lambda$, $h_\lambda$ và $p_\lambda$ (@def:symf-monomial, @def:symf-complete, @def:symf-power-sum), phép đối hợp $\omega$ (@thm:symf-omega) và các số $z_\lambda$ (@prop:symf-power-expansions). Từ D1, bạn cần các [[formal-power-series|chuỗi lũy thừa hình thức]] (@def:formal-power-series), đạo hàm của chúng (@prop:gf-derivative) và các [[regular-graph|đồ thị chính quy]]. Từ D2, bạn cần các quy tắc của $\exp$ (@lem:smb-exp-log). Từ A2, bạn cần các [[bilinear-form|dạng song tuyến tính]], các [[dual-basis|cơ sở đối ngẫu]] và [[tensor-product|tích tensor]] (@def:tp-tensor-product), và từ A1, bạn cần ý nghĩa của tính [[positive-definite|xác định dương]].
