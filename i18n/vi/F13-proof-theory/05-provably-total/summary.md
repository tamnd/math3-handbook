---
title: "Tóm tắt"
source: content/F13-proof-theory/05-provably-total/summary.md
source_hash: "fd3bf4bd"
translator: agent
reviewed_by: ""
---

- Một hàm là toàn phần chứng minh được trong một lý thuyết $T$ nếu có *một chương trình nào đó* tính nó và $T$ chứng minh rằng chương trình này dừng với mỗi đầu vào (@def:ptot-provably-total). Một chương trình khác cho cùng hàm ấy có thể là một chương trình mà $T$ không tin (@prop:ptot-other-program).
- Nếu $T$ là c.e. và mọi câu $\mathrm{Tot}(e)$ mà nó chứng minh đều đúng thì có một hàm toàn phần tính được không phải là toàn phần chứng minh được trong $T$ (@thm:ptot-diagonal).
- Hệ thống phân cấp tăng nhanh lặp lại tại các số thứ tự kế tiếp và lấy đường chéo tại các số thứ tự giới hạn (@def:ptot-fast-growing). Mỗi hàm trội hơn các hàm đứng trước nó, kể từ một đối số mà chuẩn cho biết (@thm:ptot-domination).
- Hệ thống phân cấp Hardy đếm từng bước đơn lẻ (@def:ptot-hardy). Nó có một luật tổng cho các tổng chuẩn, và $H_{\omega^\alpha} = F_\alpha$ tại mọi đối số (@thm:ptot-hardy).
- Với mỗi $\alpha < \varepsilon_0$, lý thuyết $\mathsf{PA}$ chứng minh rằng một chương trình của $F_\alpha$ là toàn phần (@thm:ptot-fast-total). Có một chứng minh cho mỗi $\alpha$, và không có chứng minh nào cho tất cả các $\alpha$ cùng một lúc.
- Một dãy có kiểm soát không thể lấy một mã dài mới trước khi hạn mức cho phép (@def:ptot-controlled). Độ dài của nó ở dưới một hàm của hệ thống phân cấp Hardy, và chỉ số của hàm này chỉ phụ thuộc vào mã bắt đầu và hàm kiểm soát (@thm:ptot-controlled).
- Các tên của Chương 4 cho ta một đường đi sai với mỗi đầu vào: trong các dãy suy diễn của nó, mọi công thức đều sai, trừ $\exists y \, \theta(n, y)$. Các số thứ tự của đường đi này giảm và có kiểm soát, và ở cuối đường đi có một nhân chứng (@lem:ptot-false-path).
- Vậy một hàm là toàn phần chứng minh được trong $\mathsf{PA}$ khi và chỉ khi có một chương trình nào đó tính nó trong thời gian $F_\alpha(n + 1)$ với một $\alpha < \varepsilon_0$ (@thm:ptot-classification). Hàm $F_{\varepsilon_0}$ tính được và toàn phần, và $\mathsf{PA}$ không chứng minh chương trình nào của hàm này là toàn phần (@cor:ptot-epsilon).
- Nguyên lý phản xạ $\mathrm{Rfn}_{\mathsf{PA}}$ nói rằng $\mathsf{PA}$ chỉ chứng minh các câu đúng trong số các câu có dạng “chương trình này dừng trên đầu vào này”. Nguyên lý ấy mạnh hơn tính phi mâu thuẫn (@prop:ptot-beyond-consistency) và mạnh bằng tính toàn phần của $F_{\varepsilon_0}$ (@thm:ptot-reflection-equivalent).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{Run}(e, x, s)$ | $s$ là mã của một lần chạy trọn vẹn của chương trình $e$ trên đầu vào $x$ | @sec:ptot-definition |
| $U(s)$ | đầu ra của lần chạy $s$ | @sec:ptot-definition |
| $\mathrm{Tot}(e)$ | chương trình $e$ dừng với mỗi đầu vào | @sec:ptot-definition |
| $f^{(k)}$ | $f$ được lặp lại $k$ lần | @sec:ptot-fast |
| $F_\alpha$ | hàm có chỉ số $\alpha$ trong hệ thống phân cấp tăng nhanh | @sec:ptot-fast |
| $\alpha \to_n \beta$ | một đường đi với số $n$ dẫn từ $\alpha$ đến $\beta$ | @sec:ptot-fast |
| $H_\alpha$ | hàm có chỉ số $\alpha$ trong hệ thống phân cấp Hardy | @sec:ptot-hardy |
| $\operatorname{cd}(a, n, i)$, $\operatorname{nb}(a, n, i)$ | mã và số sau $i$ bước của đường đi Hardy từ $(a, n)$ | @sec:ptot-lower |
| $\hat{\omega}^a$ | mã của lũy thừa $\omega^\alpha$, nếu $a$ là mã của $\alpha$ | @sec:ptot-lower |
| $D(a)$ | đường đi Hardy từ mã $a$ kết thúc với mỗi số | @sec:ptot-lower |
| $g^{(i)}(n)$ | hạn mức cho chuẩn của phần tử số $i$ của một dãy có kiểm soát | @sec:ptot-controlled |
| $\hat{\eta}$ | $\eta$ với mỗi số mũ được tăng thêm $k$ | @sec:ptot-controlled |
| $\operatorname{next}(h)$ | tiền đề của tên $h$ mà đường đi sai chọn | @sec:ptot-classification |
| $F_{\varepsilon_0}$ | hàm đường chéo $n \mapsto F_{e_n}(n)$ | @sec:ptot-classification |
| $\mathrm{Rfn}_T$ | nguyên lý phản xạ của $T$ | @sec:ptot-reflection |
