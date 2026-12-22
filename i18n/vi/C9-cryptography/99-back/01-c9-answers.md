---
title: "Đáp án bài kiểm tra"
source: content/C9-cryptography/99-back/01-c9-answers.md
source_hash: "12040b38"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là các đáp án cho @sec:c9-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục dạy kỹ năng đó, và nhãn của kết quả chính của nó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Theo định lý Fermat nhỏ, $3^6 \equiv 1 \pmod 7$. Vì $100 = 6 \cdot 16 + 4$, ta được $3^{100} \equiv 3^4 = 81 \equiv 4 \pmod 7$. (F1, Mục 9.5, @thm:fermat-little, và T1, Mục 1.7, @alg:zn-power-mod.)
2. Các số $2, 7, 12, 17, 22, 27, 32$ đồng dư với $2$ modulo $5$. Chỉ $17$ đồng dư với $3$ modulo $7$, nên $x = 17$. (T1, Mục 1.4, @thm:zn-crt-map.)
3. Cấp là một ước của $\varphi(11) = 10$. Ta có $2^2 = 4$ và $2^5 = 32 \equiv -1$ modulo $11$, nên cấp không phải là $1$, $2$ hay $5$. Vậy cấp là $10$, và $2$ là một căn nguyên thủy modulo $11$. (T1, Mục 2.1, @def:ord-order, @prop:ord-divides.)
4. $3^{(13 - 1)/2} = 3^6 = 27^2 \equiv 1^2 = 1 \pmod{13}$, nên $3$ là một số chính phương. Các căn của nó là $4$ và $9$, vì $4^2 = 16 \equiv 3$ và $9 \equiv -4$. (T1, Mục 3.2, @thm:qres-euler-criterion.)
5. Với $(0, 1) + (2, 1)$, hệ số góc là $\lambda = 0$. Vì vậy $x_3 = 0 - 0 - 2 \equiv 3$ và $y_3 = \lambda(0 - 3) - 1 \equiv 4$, và tổng là $(3, 4)$. Với $2(0, 1)$, hệ số góc là $\lambda = 1/2 \equiv 3$. Vì vậy $x_3 = 9 \equiv 4$ và $y_3 = 3(0 - 4) - 1 = -13 \equiv 2$, và điểm gấp đôi là $(4, 2)$. (T4, Mục 2.2, @prop:glaw-formulas.)
6. Tại $x = 0, 1, 6$ vế phải bằng $0$, và mỗi giá trị cho một điểm. Tại $x = 4$ và $x = 5$ nó bằng $4$ và $1$, là các số chính phương, và mỗi giá trị cho hai điểm. Tại $x = 2$ và $x = 3$ nó bằng $6$ và $3$, không phải là số chính phương modulo $7$. Cùng với $O$ có $3 + 4 + 1 = 8$ điểm. Số này là $p + 1$, đúng như phải có khi $p \equiv 3 \pmod 4$. (T4, Mục 6.5, @prop:ecff-x3-minus-x.)
7. Số điểm chênh với $102$ không quá $2\sqrt{101} = 20.0998$. Vì vậy nó nằm giữa $82$ và $122$. (T4, Mục 6.3, @thm:ecff-hasse.)
8. Bit $c$ bằng $1$ khi $m = 1$, $k = 0$ hoặc $m = 0$, $k = 1$. Hai biến cố này có các xác suất $0.3 \cdot 0.6 = 0.18$ và $0.7 \cdot 0.4 = 0.28$. Vì vậy đáp số là $0.18/0.46 = 0.391304$. Trước khi bạn thấy $c$, xác suất là $0.3$, nên dãy đệm này có để lộ thông tin. (P1, Mục 2.2, @thm:bayes.)
9. $X$ có kỳ vọng $50$ và phương sai $100 \cdot \frac14 = 25$. Vì vậy chặn là $25/10^2 = \frac14$. (P1, Mục 4.6, @thm:chebyshev-inequality.)
10. Nó bằng nửa tổng các hiệu, $\frac12 \left( \frac16 + \frac1{12} + \frac1{12} \right) = \frac16$. (P1, Mục 12.7, @prop:markov-tv-formula.)
11. Số lần chạy có phân phối hình học với tham số $\frac14$, nên kỳ vọng của nó là $4$. Cả $8$ lần chạy đầu đều thất bại với xác suất $(3/4)^8 = 0.100113$. (P1, Mục 5.2, @prop:dl-geometric-mean-variance.)
12. $\alpha(\alpha + 1) = \alpha^2 + \alpha = (\alpha + 1) + \alpha = 1$, vì $\alpha + \alpha = 0$. Ngoài ra $(\alpha + 1)^2 = \alpha^2 + 1 = \alpha$. (A5, Mục 5.1, @ex:ffld-f4.)
13. Nó có bốn nghiệm $1, 3, 5$ và $7$. Trong một trường, và trong mọi miền nguyên, một đa thức bậc $2$ có không quá $2$ nghiệm. $\mathbb{Z}/8\mathbb{Z}$ không phải là một miền nguyên, vì $2 \cdot 4 = 0$. (A4, Mục 3.1, @prop:idom-roots.)
14. Chỉ số là giá trị tuyệt đối của định thức, $4 \cdot 3 - 1 \cdot 1 = 11$. (A3, Mục 8.4, @prop:fab-index-det.)
15. Hình chiếu là $\frac{7}{17}(4, 1)$, vì tích trong là $7$ và $4^2 + 1^2 = 17$. Kết quả là $\left( -\frac{11}{17}, \frac{44}{17} \right)$, có độ dài $\frac{11}{17}\sqrt{17} = 2.667892$. Tích của nó với $\sqrt{17}$ là $11$, định thức của câu 14. (A1, Mục 10.5, @alg:gram-schmidt.)
