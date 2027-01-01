---
title: "Tóm tắt"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/summary.md
source_hash: "aa3d7077"
translator: agent
reviewed_by: ""
---

- Một hàm tựa đối xứng có cùng một hệ số cho mọi đơn thức có cùng hợp thành (@def:qsym-ring). Các $M_\alpha$ và các $F_\alpha$ với $\alpha \vDash n$ là các $\mathbb{Z}$-cơ sở của $\operatorname{QSym}^n$ (@prop:qsym-bases), và tích của các $M_\alpha$ cho bởi các cách trộn có chồng (@prop:qsym-product).
- Các P-phân hoạch của một tập sắp thứ tự được gán nhãn có hàm sinh $\sum_w F_{n, \operatorname{Des}(w)}$, với tổng lấy theo các mở rộng tuyến tính (@thm:qsym-fundamental-lemma).
- Tích của các $F_\alpha$ cho bởi các cách trộn của từ (@thm:qsym-shuffle).
- $s_{\lambda/\mu} = \sum_T F_{n, \operatorname{Des}(T)}$, với tổng lấy theo các bảng Young chuẩn, nhờ phép đưa về bảng chuẩn (@thm:qsym-schur). Vậy $K_{\lambda/\mu, \alpha}$ đếm các bảng Young chuẩn có $\operatorname{Des}(T) \subseteq D(\alpha)$ (@cor:qsym-kostka-descent).
- Với $x_i = q^{i-1}$ (@prop:qsym-principal), công thức móc cho hàm sinh của chỉ số chính của các bảng Young chuẩn (@thm:qsym-major-hook).
- Các hàm Schur dải băng là các tổng đan dấu của các $h_\beta$, và chúng đếm các bảng Young và các hoán vị có một tập điểm giảm cho trước (@prop:qsym-ribbon).
- Hàm đối xứng sắc độ có một khai triển theo các tổng lũy thừa và một khai triển với các hệ số $\ge 0$ theo các $F_\alpha$ (@thm:qsym-chromatic). Với đồ thị không so sánh được của một tập sắp thứ tự không chứa $(\mathbf{3} + \mathbf{1})$, các hệ số của hàm này theo các $e_\lambda$ đều $\ge 0$ (@thm:qsym-stanley-stembridge).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\alpha \vDash n$ | $\alpha$ là một hợp thành của $n$ | @sec:qsym-ring |
| $D(\alpha)$ | tập các tổng riêng phần của $\alpha$ nhỏ hơn $n$ | @sec:qsym-ring |
| $\operatorname{QSym}$, $\operatorname{QSym}^n$ | các hàm tựa đối xứng, các hàm tựa đối xứng bậc $n$ | @sec:qsym-ring |
| $M_\alpha$ | hàm tựa đối xứng đơn thức | @sec:qsym-ring |
| $F_{n, D}$, $F_\alpha$ | hàm tựa đối xứng cơ bản | @sec:qsym-ring |
| $\theta$ | một cách gán nhãn của một tập sắp thứ tự | @sec:qsym-p-partitions |
| $K_{P, \theta}$ | hàm sinh của các $(P, \theta)$-phân hoạch | @sec:qsym-p-partitions |
| $\mathcal{L}(P, \theta)$ | các từ của các mở rộng tuyến tính của $P$ | @sec:qsym-p-partitions |
| $\operatorname{Sh}(u, v)$ | các cách trộn của hai từ $u$ và $v$ | @sec:qsym-shuffle |
| $\operatorname{SYT}(\lambda/\mu)$ | các bảng Young chuẩn có hình dạng $\lambda/\mu$ | @sec:qsym-schur |
| $\operatorname{Des}(T)$ | tập điểm giảm của một bảng Young chuẩn | @sec:qsym-schur |
| $\operatorname{std}(U)$ | bảng Young nhận được từ $U$ bằng phép đưa về bảng chuẩn | @sec:qsym-schur |
| $\operatorname{maj}(T)$ | chỉ số chính của một bảng Young chuẩn $T$, tổng các điểm giảm của nó | @sec:qsym-major-index |
| $\operatorname{comaj}(T)$ | tổng các $n - j$ theo các điểm giảm $j$ của $T$ | @sec:qsym-major-index |
| $R_\alpha$, $r_\alpha$ | dải băng của $\alpha$ và hàm Schur của nó | @sec:qsym-ribbons |
| $\alpha \cdot \beta$, $\alpha \odot \beta$ | phép ghép nối và phép ghép nối gần của hai hợp thành | @sec:qsym-ribbons |
| $X_G$ | hàm đối xứng sắc độ của $G$ | @sec:qsym-chromatic |
| $\lambda(S)$ | phân hoạch gồm cỡ của các thành phần liên thông của $(V, S)$ | @sec:qsym-chromatic |
| $P_o$ | tập sắp thứ tự của một định hướng không chu trình $o$ | @sec:qsym-chromatic |
| $\operatorname{inc}(P)$ | đồ thị không so sánh được của $P$ | @sec:qsym-chromatic |
