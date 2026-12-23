---
title: Đáp án bài kiểm tra
source: content/A5-galois-theory/99-back/01-a5-answers.md
source_hash: "fdb20414"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:a5-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của A3, A4 hay A2 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Các chu trình $(1\,2)$ và $(3\,4\,5)$ rời nhau, nên cấp của $\sigma$ là bội chung nhỏ nhất của các độ dài của chúng, $\operatorname{lcm}(2, 3) = 6$. Một chuyển vị là lẻ và một 3-chu trình là chẵn, nên $\sigma$ lẻ và dấu của nó là $-1$. (A3, Mục 6.1 và 6.3.)
2. Dấu là một đồng cấu từ $S_n$ lên nhóm $\{1, -1\}$ với phép nhân, và hạt nhân của nó là $A_n$. Một hạt nhân là một nhóm con chuẩn tắc. Định lý đẳng cấu thứ nhất cho $S_n/A_n \cong \{1, -1\}$, một nhóm cyclic cấp 2, nên $A_n$ có chỉ số 2. (A3, Mục 3.5, 6.3 và 6.5.)
3. $\mathbb{Z}/12$ có đúng một nhóm con với mỗi cấp $d$ chia hết 12: $\{0\}$, $\langle 6 \rangle$ cấp 2, $\langle 4 \rangle$ cấp 3, $\langle 3 \rangle$ cấp 4, $\langle 2 \rangle$ cấp 6, và cả nhóm. Một nhóm con chứa một nhóm con khác khi và chỉ khi cấp của nhóm thứ hai chia hết cấp của nhóm thứ nhất. Vậy dàn có hình dạng của các ước của 12: $\{0\}$ ở dưới cùng, $\langle 6 \rangle$ và $\langle 4 \rangle$ ở trên nó, rồi $\langle 3 \rangle$ ở trên $\langle 6 \rangle$ và $\langle 2 \rangle$ ở trên cả hai, và cả nhóm ở trên cùng. (A3, Mục 2.2 và 2.7.)
4. Mọi số đều có thể được đưa tới 4, nên quỹ đạo của 4 là $\{1, 2, 3, 4\}$. Nhóm con ổn định là tập các hoán vị giữ cố định 4, một bản sao của $S_3$ có 6 phần tử. Định lý quỹ đạo-nhóm con ổn định nói $|S_4| = 4 \cdot 6 = 24$, và điều này đúng. (A3, Mục 4.2 và 4.3.)
5. $|S_4| = 24 = 2^3 \cdot 3$, nên một 2-nhóm con Sylow có cấp 8. Theo định lý Sylow thứ ba, số các nhóm con đó chia hết 3 và là số lẻ, nên nó bằng 1 hoặc 3. Nếu nó bằng 1, nhóm con đó sẽ chứa mọi phần tử có cấp là một lũy thừa của 2. Đó là 6 chuyển vị, 3 tích của hai chuyển vị rời nhau và 6 chu trình độ dài 4. Cùng với phần tử đơn vị, ta có 16 phần tử, nhiều hơn 8. Vậy có 3 nhóm con. Chúng là ba bản sao của $D_4$, mỗi bản ứng với một cách đặt 1, 2, 3 và 4 vào các đỉnh của một hình vuông. (A3, Mục 5.3.)
6. Trong chuỗi $S_4 \supset A_4 \supset V_4 \supset \{e\}$, mỗi nhóm là chuẩn tắc trong nhóm đứng trước nó, và các nhóm thương có cấp 2, 3 và 4. Các nhóm cấp 2 và cấp 3 là cyclic, và $V_4$ là abel, nên cả ba nhóm thương đều abel và $S_4$ giải được. A3 chứng minh rằng $S_n$ giải được khi và chỉ khi $n \le 4$, nên $S_5$ không giải được. (A3, Mục 6.5 và 10.1.)
7. Ánh xạ $\mathbb{Z}[x] \to \mathbb{Z}[i]$ biến $f$ thành $f(i)$ là một đồng cấu vành, và nó là toàn ánh, vì $a + bx$ được biến thành $a + bi$. Đa thức $x^2 + 1$ là monic, nên mọi $f$ đều chia được cho nó: $f = (x^2 + 1)q + a + bx$ với $a$ và $b$ là các số nguyên. Khi đó $f(i) = a + bi$, bằng $0$ chỉ khi $a = b = 0$. Vậy hạt nhân là $(x^2 + 1)$, và định lý đẳng cấu thứ nhất cho $\mathbb{Z}[x]/(x^2 + 1) \cong \mathbb{Z}[i]$. (A4, Mục 2.2 và 5.2.)
8. Đa thức $x^2 + x + 1$ có bậc 2 và không có nghiệm trong $\mathbb{F}_2$, vì các giá trị của nó tại $0$ và $1$ đều bằng $1$. Vậy nó bất khả quy, và vành thương là một trường. Các phần tử của nó là $0$, $1$, $\alpha$ và $\alpha + 1$. Từ $\alpha^2 = \alpha + 1$ ta được $\alpha \cdot \alpha = \alpha + 1$, $\alpha(\alpha + 1) = \alpha^2 + \alpha = 1$ và $(\alpha + 1)^2 = \alpha^2 + 1 = \alpha$. (A4, Mục 2.6 và 6.1.)
9. $x^2 - 2$ không có nghiệm hữu tỉ, vì $\sqrt2$ vô tỉ, nên nó bất khả quy trên $\mathbb{Q}$ và $(x^2 - 2)$ là tối đại. $x^2 - 1 = (x - 1)(x + 1)$, nên các lớp của $x - 1$ và $x + 1$ là các ước của không khác không trong $\mathbb{Q}[x]/(x^2 - 1)$. Vành đó không phải là một trường, và $(x^2 - 1)$ không tối đại. (A4, Mục 2.4 và 2.6.)
10. Dùng tiêu chuẩn Eisenstein với $p = 5$: số nguyên tố 5 chia hết các hệ số $-10$ và $5$ sau hệ số cao nhất, nó không chia hết hệ số cao nhất 1, và $25$ không chia hết hạng tử tự do $5$. (A4, Mục 6.3.)
11. $x^6 - 1 = x^2(x^4 - 1) + (x^2 - 1)$, và $x^4 - 1 = (x^2 + 1)(x^2 - 1)$ với dư $0$. Vậy ước chung lớn nhất là $x^2 - 1$. (A4, Mục 4.3 và 5.2.)
12. Theo định lý nhị thức, $(a + b)^p = \sum_{k=0}^{p} \binom{p}{k} a^k b^{p-k}$. Với $0 < k < p$, số nguyên tố $p$ chia hết $\binom{p}{k} = \frac{p!}{k!(p-k)!}$, vì nó chia hết tử số mà không chia hết mẫu số, nên các số hạng đó bằng $0$ trong $R$. Chỉ còn lại $a^p + b^p$. Trong $\mathbb{F}_p$, ánh xạ $a \mapsto a^p$ bảo toàn phép cộng, nên bằng quy nạp $(1 + \dots + 1)^p = 1 + \dots + 1$, và mọi phần tử của $\mathbb{F}_p$ là một tổng các số một. Vậy $a^p = a$. (A4, Mục 3.4.)
13. Một đa thức bậc 2 bất khả quy khi và chỉ khi nó không có nghiệm. Kiểm tra các giá trị tại $0$, $1$ và $2$ còn lại ba đa thức: $x^2 + 1$, $x^2 + x + 2$ và $x^2 + 2x + 2$. Điều này khớp với số đếm $(3^2 - 3)/2 = 3$. (A4, Mục 6.1 và 6.4.)
14. Theo công thức tháp, $12 = [L : K][K : F] = 3[L : K]$, nên $[L : K] = 4$. Các số $a + b\sqrt2$ là toàn bộ $\mathbb{Q}(\sqrt2)$, nên $1$ và $\sqrt2$ sinh ra nó. Nếu $a + b\sqrt2 = 0$ với $b \ne 0$, thì $\sqrt2 = -a/b$ là số hữu tỉ, điều này sai. Vậy $b = 0$, khi đó $a = 0$, và $1$ và $\sqrt2$ độc lập tuyến tính. (A2, Mục 1.1 và 1.7.)
15. Ma trận đồng hành của $x^3 + a_2x^2 + a_1x + a_0$ có các số một ở dưới đường chéo và cột cuối là $-a_0, -a_1, -a_2$. Với $x^3 - 2$ nó là
$$C = \begin{bmatrix} 0 & 0 & 2 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{bmatrix}.$$
Khi đó
$$xI - C = \begin{bmatrix} x & 0 & -2 \\ -1 & x & 0 \\ 0 & -1 & x \end{bmatrix},$$
và khai triển định thức theo hàng đầu tiên cho $x \cdot x^2 + (-2) \cdot \big((-1)(-1) - x \cdot 0\big) = x^3 - 2$. Đa thức đặc trưng của một ma trận đồng hành luôn là chính đa thức đó. (A2, Mục 7.2.)
