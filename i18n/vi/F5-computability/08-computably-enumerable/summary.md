---
title: Tóm tắt
source: content/F5-computability/08-computably-enumerable/summary.md
source_hash: "79001744"
translator: agent
reviewed_by: ""
---

- Một tập là đếm được một cách hiệu quả khi nó là miền xác định $W_e$ của một hàm bộ phận tính được. Một cách tương đương, nó là tập giá trị của một hàm như vậy, hoặc rỗng hoặc là tập giá trị của một hàm toàn phần, hoặc là phép chiếu của một quan hệ quyết định được (@def:cenum-ce, @thm:cenum-equivalent-forms, @fig:cenum-forms). Các tập c.e. đóng với phép hợp, phép giao, nghịch ảnh và phép chiếu (@prop:cenum-union, @prop:cenum-projection).
- Một tập quyết định được đúng khi nó và phần bù của nó là tập c.e.; bộ quyết định chờ một trong hai bộ liệt kê (@thm:cenum-complement, @alg:cenum-decide, @fig:cenum-two-listers). $K$ và $K_0$ là tập c.e. và không quyết định được, nên phần bù của chúng không là tập c.e. (@prop:cenum-k-ce).
- Các hệ quả của một lý thuyết có tập tiên đề c.e. tạo thành một tập c.e., và một lý thuyết đầy đủ như vậy là quyết định được (@thm:cenum-theories, @prop:cenum-complete-decidable, @fig:cenum-theory).
- Rice-Shapiro: một hàm thuộc một lớp c.e. đúng khi một phần hữu hạn của nó thuộc lớp đó. Vậy $\mathrm{Tot}$, $\overline{\mathrm{Tot}}$, $E$ và $\mathrm{Fin}$ không là tập c.e. (@thm:cenum-rice-shapiro, @prop:cenum-tot, @fig:cenum-rice-shapiro, @fig:cenum-landscape).
- Định lý đệ quy Kleene: mọi hàm toàn phần tính được $f$ có một $e$ với $\varphi_{f(e)} = \varphi_e$, thực ra có vô hạn chỉ số như vậy; một phiên bản có tham số cũng đúng. Nó chứng minh lại định lý Rice (@thm:cenum-recursion, @prop:cenum-parameters, @fig:cenum-recursion).
- Có chương trình xuất ra số hiệu của chính nó, và một chương trình Go in ra chính văn bản của nó nhờ một khuôn mẫu có một chỗ trống. Bổ đề đường chéo của F2 là cùng một cách dựng (@prop:cenum-quine, @fig:cenum-quine).
- $\{ e : \varphi_e(e) = 0 \}$ và $\{ e : \varphi_e(e) = 1 \}$ là tập c.e., rời nhau và không tách được bằng tập quyết định được (@def:cenum-inseparable, @thm:cenum-inseparable, @fig:cenum-inseparable).

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{A}$ | phần bù $\mathbb{N} \setminus A$ | @sec:cenum-complement |
| $\theta \subseteq \psi$ | $\psi$ mở rộng hàm hữu hạn $\theta$ | @sec:cenum-rice-shapiro |
| $E$ | các chỉ số của hàm rỗng | @sec:cenum-rice-shapiro |
| $\mathrm{Fin}$ | các chỉ số có miền xác định hữu hạn | @sec:cenum-rice-shapiro |
