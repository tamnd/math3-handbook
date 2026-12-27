---
title: "Tóm tắt"
source: content/F8-model-theory/04-quantifier-elimination/summary.md
source_hash: "1c6a54b6"
translator: agent
reviewed_by: ""
---

- Lượng từ $\exists x$ là một phép chiếu. Khử lượng từ này có nghĩa là mô tả cái bóng của một tập mà không nói tới $x$. Kết quả phụ thuộc vào cấu trúc và vào ngôn ngữ (@ex:qelm-three-fields, @prop:qelm-rational-squares).
- Nếu $T$ có tính chất khử lượng từ, thì mỗi phép nhúng giữa các mô hình là sơ cấp (@prop:qelm-elementary). Lý thuyết $T$ đầy đủ nếu có một cấu trúc nhúng được vào mọi mô hình (@prop:qelm-complete).
- Tiêu chuẩn: cho hai mô hình có một cấu trúc con chung $\mathfrak{A}$. Lý thuyết $T$ có tính chất khử lượng từ khi và chỉ khi, với một hội các literal trên $\mathfrak{A}$, một nghiệm trong một mô hình luôn cho ta một nghiệm trong một mở rộng sơ cấp của mô hình kia (@thm:qelm-test).
- Lý thuyết $T$ đầy đủ theo mô hình khi và chỉ khi mỗi mô hình đóng tồn tại trong mỗi mô hình lớn hơn, và cũng khi và chỉ khi mỗi công thức tương đương với một công thức tồn tại (@thm:qelm-robinson-test).
- Các tập vô hạn, các không gian vectơ vô hạn và các nhóm abel chia được có thứ tự có tính chất khử lượng từ (@thm:qelm-examples, @thm:qelm-doag). Trong trường hợp cuối cùng, các tập con định nghĩa được của đường thẳng là các hợp hữu hạn của các điểm và các khoảng (@cor:qelm-doag-line).
- Các số nguyên với $+$, $<$, $0$, $1$ và tính chia hết cho mỗi $n$ có tính chất khử lượng từ (@thm:qelm-presburger). Vậy lý thuyết này và số học Presburger là đầy đủ và quyết định được (@cor:qelm-presburger-complete, @cor:qelm-pr-complete).
- Mỗi mô hình của một lý thuyết quy nạp là một cấu trúc con của một mô hình đóng tồn tại (@thm:qelm-existentially-closed). Lý thuyết ấy có một bạn mô hình khi và chỉ khi các mô hình đóng tồn tại có một hệ tiên đề (@thm:qelm-companion). Lý thuyết các nhóm không có bạn mô hình (@thm:qelm-groups).
- Thuật toán Cooper thay $\exists x$ bằng hữu hạn điểm thử (@alg:qelm-cooper). Mỗi thuật toán quyết định các câu về phép cộng các số tự nhiên đều chậm trên một số câu (@thm:qelm-fischer-rabin).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $T^+$ | lý thuyết $T$ có tên cho mỗi công thức | 4.2 |
| $\operatorname{DOAG}$ | lý thuyết các nhóm abel chia được có thứ tự | 4.5 |
| $D_n$ | vị từ chỉ các bội của $n$ | 4.6 |
| $\mathcal{L}_{\mathbb{Z}}$ | ngôn ngữ có $+$, $<$, $0$, $1$ và $D_n$ với $n \geq 2$ | 4.6 |
| $T_{\mathbb{Z}}$ | lý thuyết các số nguyên với phép cộng, thứ tự và tính chia hết cho mỗi $n$ | 4.6 |
| $\varphi_{-\infty}$ | dạng của $\varphi$ ứng với các giá trị của $x$ nằm dưới mọi cận | 4.6 |
| $T^{*}$ | một bạn mô hình của $T$ | 4.8 |
