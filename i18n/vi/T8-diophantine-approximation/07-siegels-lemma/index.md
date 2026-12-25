---
title: "Bổ đề Siegel và các đa thức phụ trợ"
source: content/T8-diophantine-approximation/07-siegels-lemma/index.md
source_hash: "d32d4c83"
translator: agent
reviewed_by: ""
---

Một phân số có thể xấp xỉ $\sqrt[3]{2}$ tốt đến mức nào? Định lý Liouville về xấp xỉ nói rằng $\lvert\sqrt[3]{2} - p/q\rvert$ ít nhất bằng một hằng số nhân với $q^{-3}$. Số mũ $3$ là sự thật, hay chỉ là giới hạn của một phương pháp? Chương này chứng minh định lý Thue năm 1909: với một số đại số bậc $n \geq 3$, mỗi số mũ lớn hơn $\frac n2 + 1$ chỉ cho phép hữu hạn phân số. Với $\sqrt[3]{2}$, đó là $2.5$ thay cho $3$. @fig:dsie-exponents so sánh số mũ của Thue với số mũ của bốn định lý khác.

::: figure fig:dsie-exponents {fig=t8-dsie-exponents width=0.85}
Năm số mũ với các bậc từ $n = 2$ đến $10$. Với $n = 2$, tất cả đều bằng $2$. Số mũ của Siegel bằng số mũ của Thue với $3 \leq n \leq 6$ và nhỏ hơn từ $n = 7$ trở đi.
:::

Chứng minh này là khuôn mẫu cho mọi chứng minh sau này thuộc loại đó. Nó dựng một đa thức hai biến bằng bổ đề Siegel, rồi chặn trên và chặn dưới một giá trị tại hai phân số tốt. Trước hết, ta cải tiến bổ đề Siegel bằng các cực tiểu liên tiếp. Sau đó là chỉ số, đa thức của Thue, một định thức, và chứng minh. Hai mục cuối nói chứng minh không cho điều gì, và Dyson cùng Roth đã đi xa hơn như thế nào.

## Mục tiêu

Sau chương này, bạn có thể:

- tính năm số mũ với một bậc cho trước;
- tính dàn các nghiệm nguyên của một hệ tuyến tính và đối thể tích của nó;
- tính chỉ số của một đa thức và dùng các quy tắc của nó;
- dựng đa thức của Thue và chặn các hệ số của nó;
- chứng minh định lý Thue với các lựa chọn theo đúng thứ tự;
- nói được cận nào là hữu hiệu, và đếm nghiệm bằng nguyên lý khoảng trống.

## Kiến thức cần có

Từ Chương 1, bạn cần các cực tiểu liên tiếp và định lý Minkowski thứ hai (@thm:dgeo-second-theorem). Từ Chương 5, bạn cần bổ đề Siegel dạng đơn giản (@lem:dgsc-siegel). Từ T2, bạn cần đối thể tích của một dàn (@def:geon-covolume), từ A3 là dạng chuẩn Smith (@thm:fab-smith), và từ A4 là bổ đề Gauss (@thm:pring-gauss-lemma).
