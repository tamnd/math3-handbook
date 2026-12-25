---
title: "Định lý Roth"
source: content/T8-diophantine-approximation/08-roth/index.md
source_hash: "807d095f"
translator: agent
reviewed_by: ""
---

Liouville cho phép số mũ $n$ với một số đại số bậc $n$, Thue cho phép $\frac n2 + 1$, và Dyson cho phép $\sqrt{2n}$. Định lý Roth năm 1955 đạt đến $2$, và định lý Dirichlet cho thấy đó là điểm cuối: một số vô tỉ đại số chỉ có hữu hạn phân số với $\lvert\alpha - p/q\rvert < q^{-2-\varepsilon}$. @fig:drot-convergents cho thấy các số mũ $e$ với $\lvert\sqrt[3]2 - p/q\rvert = q^{-e}$ của các phân số hội tụ của $\sqrt[3]2$.

::: figure fig:drot-convergents {fig=t8-drot-convergents width=0.9}
Các số mũ của các phân số hội tụ $p_n/q_n$ của $\sqrt[3]2$ với $1 \leq n \leq 44$, theo $\log_{10}q_n$. Các đường thẳng là các số mũ $3$, $2.5$, $\sqrt6$ và $2$ của Liouville, Thue và Siegel, Dyson và Roth. Chỉ có $\frac54$ nằm trên $3$. Điểm tại $q_{34}$ là do thương riêng $534$.
:::

Chứng minh đưa phương pháp của Chương 7 lên $m$ biến. Phần lớn các đơn thức của một đa thức nhiều biến có bậc có trọng số gần mức giữa. Vì vậy, bổ đề Siegel cho một đa thức có chỉ số lớn tại $(\alpha, \dots, \alpha)$. Tại $m$ phân số tốt, chỉ số vẫn lớn. Bổ đề Roth, được chứng minh bằng các định thức Wronski suy rộng, nói rằng nó phải nhỏ.

## Mục tiêu

Sau chương này, bạn có thể:

- tính chỉ số của một đa thức nhiều biến và đếm các điểm của một hộp nằm dưới một mức có trọng số;
- dựng đa thức phụ trợ của Roth và chặn các hệ số của nó;
- dùng các định thức Wronski suy rộng, và theo dõi phép quy nạp của bổ đề Roth;
- chứng minh định lý Roth với các lựa chọn theo đúng thứ tự, và nói được chứng minh không cho điều gì;
- dùng định lý Ridout để chứng minh tính siêu việt và cho các lũy thừa của $\frac32$.

## Kiến thức cần có

Từ Chương 5, bạn cần bổ đề Siegel (@lem:dgsc-siegel). Từ Chương 7, bạn cần chỉ số (@def:dsie-index), định thức của các đạo hàm (@lem:dsie-nonvanishing) và nguyên lý khoảng trống (@lem:dsie-gap). Từ Chương 2, bạn cần số mũ của một số tính từ các thương riêng của nó (@thm:dcfr-exponent), và từ A4 là bổ đề Gauss (@thm:pring-gauss-lemma).
