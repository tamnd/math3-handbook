---
title: Đáp án bài kiểm tra
source: content/A4-rings/99-back/01-a4-answers.md
source_hash: "1dc83445"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:a4-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của A3, A2 hay F1 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. $\varphi(m + n)$ là lớp của $4m + 4n$, chính là tổng của các lớp của $4m$ và $4n$, nên $\varphi$ là một đồng cấu. Lớp của $4n$ bằng $0$ khi và chỉ khi 12 chia hết $4n$, tức là khi 3 chia hết $n$. Vậy hạt nhân là $3\mathbb{Z}$. Ảnh là $\{0, 4, 8\}$. (A3, Mục 3.1.)
2. Các lớp kề là $\{0, 4, 8\}$, $\{1, 5, 9\}$, $\{2, 6, 10\}$ và $\{3, 7, 11\}$. Nhóm thương có bốn phần tử, và lớp kề của $1$ sinh ra nó, nên nó là nhóm cyclic cấp 4, đẳng cấu với $\mathbb{Z}/4$. (A3, Mục 3.4.)
3. Định thức $\det : \mathrm{GL}_2(\mathbb{R}) \to \mathbb{R}^\times$ là một đồng cấu, vì $\det(AB) = \det A \det B$. Nó là toàn ánh: ma trận có các phần tử đường chéo $t$ và $1$ có định thức $t$. Hạt nhân của nó là $\mathrm{SL}_2(\mathbb{R})$. Định lý đẳng cấu thứ nhất cho $\mathrm{GL}_2(\mathbb{R})/\mathrm{SL}_2(\mathbb{R}) \cong \mathbb{R}^\times$. (A3, Mục 3.5.)
4. $U(15) = \{1, 2, 4, 7, 8, 11, 13, 14\}$. Phần tử 1 có cấp 1. Các phần tử 4, 11 và 14 có cấp 2, vì $4^2 = 16$, $11^2 = 121$ và $14^2 = 196$ bằng $1$ modulo 15. Các phần tử 2, 7, 8 và 13 có cấp 4: chẳng hạn $2^2 = 4$ và $2^4 = 16 \equiv 1$. (A3, Mục 1.3 và 1.6.)
5. $72 = 2^3 \cdot 3^2$. Có ba nhóm abel cấp 8 và hai nhóm abel cấp 9, nên có sáu nhóm: $\mathbb{Z}/72$, $\mathbb{Z}/2 \times \mathbb{Z}/36$, $\mathbb{Z}/2 \times \mathbb{Z}/2 \times \mathbb{Z}/18$, $\mathbb{Z}/3 \times \mathbb{Z}/24$, $\mathbb{Z}/6 \times \mathbb{Z}/12$ và $\mathbb{Z}/2 \times \mathbb{Z}/6 \times \mathbb{Z}/6$. (A3, Mục 8.4 và 8.5.)
6. Ước chung lớn nhất của các phần tử là 2, và $\det A = 16 - 24 = -8$. Vậy dạng Smith là ma trận đường chéo với các phần tử 2 và 4, vì $2 \cdot 4 = 8$. Nhóm là $\mathbb{Z}/2 \times \mathbb{Z}/4$, có cấp 8. (A3, Mục 8.3 và 8.4.)
7. $3 \cdot 5 = 15 = 2 \cdot 7 + 1$, nên nghịch đảo của 3 là 5. Trong $\mathbb{Z}/6$, $2 \cdot 3 = 0$. Nếu $2b = 1$ với một $b$ nào đó thì $3 = 3 \cdot 2b = 0 \cdot b = 0$, điều này sai. Vậy 2 không có nghịch đảo, và $\mathbb{Z}/6$ không phải là một trường. (A2, Mục 1.1.)
8. Các lớp kề là các đường thẳng song song với $W$, tức là các đường thẳng $y = x + c$. Ánh xạ $(x, y) \mapsto y - x$ tuyến tính và là toàn ánh lên $\mathbb{R}$, và hạt nhân của nó là $W$. Định lý đẳng cấu thứ nhất cho $\mathbb{R}^2/W \cong \mathbb{R}$, nên không gian thương có số chiều 1. (A2, Mục 2.2 và 2.3.)
9. $x^4 + 1 = (x^2 - x)(x^2 + x + 1) + (x + 1)$, nên thương là $x^2 - x$ và số dư là $x + 1$. Tiếp theo, $x^3 - 1 = x(x^2 - 1) + (x - 1)$ và $x^2 - 1 = (x + 1)(x - 1)$, nên $d = x - 1$. Bước đầu tiên cho $x - 1 = (x^3 - 1) \cdot 1 + (x^2 - 1) \cdot (-x)$, nên $u = 1$ và $v = -x$. (A2, Mục 5.1.)
10. $A - xI$ là ma trận tam giác trên với các phần tử đường chéo $2 - x$, nên đa thức đặc trưng là $(x - 2)^3$. Ma trận $N = A - 2I$ khác không, và $N^2 = 0$. Vậy đa thức tối tiểu là $(x - 2)^2$. (A2, Mục 5.3 và 5.4.)
11. Các nhân tử bất biến là $x - 2$ và $(x - 2)^2 = x^2 - 4x + 4$. Tích của chúng là đa thức đặc trưng, và nhân tử cuối cùng là đa thức tối tiểu. Dạng chính tắc hữu tỉ có các khối $[2]$ và $\begin{bmatrix} 0 & -4 \\ 1 & 4 \end{bmatrix}$ trên đường chéo. Dạng Jordan có một khối cỡ 2 và một khối cỡ 1, cả hai ứng với giá trị riêng 2. (A2, Mục 6.4, 7.4 và 7.5.)
12. $391 = 1 \cdot 299 + 92$, $299 = 3 \cdot 92 + 23$ và $92 = 4 \cdot 23$, nên $d = 23$. Thế ngược lại cho $23 = 299 - 3 \cdot 92 = 299 - 3(391 - 299) = 4 \cdot 299 - 3 \cdot 391$. Vậy $u = -3$ và $v = 4$. (F1, Mục 8.4 và 8.5.)
13. $p$ chia hết $a \cdot a$, nên theo bổ đề Euclid, $p$ chia hết $a$ hoặc $p$ chia hết $a$. Trong cả hai trường hợp, $p$ chia hết $a$. (F1, Mục 9.1.)
14. Hai phương trình đồng dư đầu tiên cho $x \equiv 5 \pmod{12}$. Khi đó $5 + 12k \equiv 3 \pmod 5$ cho $2k \equiv 3$, nên $k \equiv 4 \pmod 5$ và $x = 53$. Theo định lý phần dư Trung Hoa, các nghiệm là các số nguyên $x \equiv 53 \pmod{60}$. (F1, Mục 9.6.)
15. $ab = ba$, nên $\sim$ có tính phản xạ. Nếu $ad = bc$ thì $cb = da$, nên $\sim$ có tính đối xứng. Cho $ad = bc$ và $cf = de$. Khi đó $adf = bcf = bde$, nên $d(af - be) = 0$. Vì $d \ne 0$, $af = be$, và $\sim$ có tính bắc cầu. (F1, Mục 6.3.)
