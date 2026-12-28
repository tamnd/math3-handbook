---
title: "Tóm tắt"
source: content/F13-proof-theory/10-second-order-arithmetic/summary.md
source_hash: "5a845c91"
translator: agent
reviewed_by: ""
---

- Có một chương trình tính một dãy không giảm các phân số nhỏ hơn 1, và dãy này có một giới hạn mà không chương trình nào tính được (@prop:soar-specker).
- Lý thuyết $\mathsf{RCA}_0$ có quy nạp cho các công thức $\Sigma^0_1$ và tiên đề nội hàm cho các công thức $\Delta^0_1$, với các tham số tập hợp (@def:soar-rca). Các ω-mô hình của nó chính là các iđêan Turing (@thm:soar-turing-ideals).
- Trên $\mathsf{RCA}_0$, các điều sau đây tương đương: $\mathsf{ACA}_0$, tập giá trị của các đơn ánh, giới hạn của các dãy không giảm bị chặn trên, và bổ đề König (@thm:soar-aca).
- Có một cây 0-1 vô hạn tính được không có đường đi nào tính được (@thm:soar-kleene-tree). Bổ đề König yếu tương đương với định lý Heine và Borel (@thm:soar-heine-borel).
- Nếu $X$ có bậc thấp thì mỗi cây 0-1 vô hạn tính được từ $X$ có một đường đi $P$ sao cho $X \oplus P$ có bậc thấp (@thm:soar-low-basis). Vậy $\mathsf{WKL}_0$ không chứng minh $\mathsf{ACA}_0$ (@cor:soar-wkl-not-aca).
- Đối với các câu không có biến tập hợp, $\mathsf{RCA}_0$ chứng minh cùng những câu như $\mathsf{I}\Sigma_1$, và $\mathsf{ACA}_0$ chứng minh cùng những câu như $\mathsf{PA}$ (@thm:soar-rca-conservative, @thm:soar-aca-conservative). Số thứ tự của $\mathsf{ACA}_0$ là $\varepsilon_0$ (@cor:soar-aca-ordinal).
- Lý thuyết $\mathsf{WKL}_0$ không chứng minh câu $\Pi_2$ nào của số học mà $\mathsf{PRA}$ không chứng minh (@cor:soar-friedman). Điều này dựa trên định lý của Harrington, mà ta chỉ phát biểu.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{L}_2$, $\mathsf{PA}_2$ | ngôn ngữ và lý thuyết về số và tập hợp | @sec:soar-language |
| $\mathsf{RCA}_0$ | lý thuyết nền | @sec:soar-language |
| $\Sigma^0_n$, $\Pi^0_n$ | các lớp công thức có tham số tập hợp, không có lượng từ trên các tập hợp | @sec:soar-language |
| $\mathrm{REC}$ | họ các tập tính được | @sec:soar-omega-models |
| $\mathsf{ACA}_0$ | $\mathsf{RCA}_0$ cùng với tiên đề nội hàm số học | @sec:soar-aca |
| $\mathsf{WKL}_0$ | $\mathsf{RCA}_0$ cùng với bổ đề König yếu | @sec:soar-wkl |
| $I_\sigma$, $J_\sigma$ | các đoạn của $\sigma$, theo các nửa và theo các phần ba | @sec:soar-wkl |
| $X \oplus \sigma$ | một lời sấm biết $X$ và các chữ số đầu tiên của một đường đi | @sec:soar-low-basis |
| $\mathsf{ATR}_0$, $\Pi^1_1\text{-}\mathsf{CA}_0$ | hai hệ mạnh nhất trong năm hệ | @sec:soar-five |
