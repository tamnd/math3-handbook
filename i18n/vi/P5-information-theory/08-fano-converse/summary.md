---
title: "Tóm tắt"
source: content/P5-information-theory/08-fano-converse/summary.md
source_hash: "926e09e8"
translator: agent
reviewed_by: ""
---

- Một phép đoán trong $k$ chữ cái với sai số $e$ để lại không quá $h(e) + e \log (k - 1)$ bit bất định (@thm:cnvs-fano). Với $M$ giá trị có xác suất như nhau, sai số ít nhất là $1 - \frac{I + 1}{\log M}$ (@cor:cnvs-uniform-guess).
- Hai phân phối trên $k$ chữ cái với khoảng cách $t$ có các entropy khác nhau không quá $h(t) + t \log (k - 1)$ (@thm:cnvs-continuity). Chứng minh dùng một ghép cặp tốt nhất (@lem:cnvs-best-coupling).
- Với một bộ mã hóa cố định và các thông điệp có xác suất như nhau, bộ giải mã tốt nhất chọn một thông điệp làm cho đầu ra có xác suất lớn nhất (@prop:cnvs-ml).
- *Phần đảo yếu.* Mỗi mã có tốc độ $R$ và độ dài $n$ có sai số trung bình ít nhất là $1 - \frac CR - \frac1{nR}$ (@thm:cnvs-weak-converse). Các bit có một sai số $b$ với $R (1 - h(b)) \le C$ (@prop:cnvs-bit-error).
- Khi có phản hồi, cận đó vẫn đúng (@thm:cnvs-feedback). Phản hồi làm cho các mã đơn giản hơn, và đối với các kênh có nhớ, phản hồi có thể làm tăng dung lượng.
- *Phần đảo mạnh.* Khi tốc độ lớn hơn dung lượng, xác suất thành công tốt nhất dần tới 0 khi $n$ tăng (@thm:cnvs-strong-converse). Chứng minh đếm các tập rời nhau gồm các từ đầu ra.
- Một hàm ước lượng luôn ở gần giá trị đúng sẽ nhận ra được phân phối đúng trong $M$ phân phối tách nhau. Vậy sai số trung bình xấu nhất của hàm ước lượng ít nhất là $s \, (1 - \frac{I + 1}{\log M})$ (@thm:cnvs-minimax). Với $d \ge 23$ đồng xu, mỗi đồng được tung $n$ lần, sai số có cấp $\frac d{\sqrt n}$ (@ex:cnvs-coins).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\varphi_k(e)$ | cận Fano $h(e) + e \log (k - 1)$ | @sec:cnvs-inequality |
| $D_m$ | tập các từ đầu ra mà bộ giải mã biến thành $m$ | @sec:cnvs-codes |
| $\lambda_m$ | sai số của thông điệp $m$ | @sec:cnvs-codes |
| $i(x; y)$ | lôgarit của $W(y \mid x) / q^*(y)$ | @sec:cnvs-strong-converse |
| $V$ | phương sai lớn nhất của $i(x; Y)$ trên mọi đầu vào $x$ | @sec:cnvs-strong-converse |
