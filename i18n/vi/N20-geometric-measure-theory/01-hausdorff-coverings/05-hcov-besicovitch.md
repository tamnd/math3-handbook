---
title: "Định lý phủ Besicovitch"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/05-hcov-besicovitch.md
source_hash: "0f91ccfd"
translator: agent
reviewed_by: ""
---

Bổ đề Vitali cần các hình cầu phóng to $5B$. Với độ đo Lebesgue, điều này tốn nhân tử $5^n$, nhưng với một độ đo $\mu$ khác, thương $\mu(5B) / \mu(B)$ có thể lớn tùy ý. Mục này chứng minh một định lý phủ không bao giờ phóng to một hình cầu. Cái giá phải trả là các hình cầu phải có tâm nằm trong tập.

## Định lý

::: theorem thm:hcov-besicovitch (Định lý phủ Besicovitch)
Đặt $N(n) = 9^n$. Cho $A \subset \mathbb{R}^n$ là một tập bất kỳ, và cho $\mathcal{F}$ là một họ các hình cầu đóng có bán kính không quá $R < \infty$. Giả sử mỗi điểm của $A$ là tâm của ít nhất một hình cầu của $\mathcal{F}$.

1. Nếu $A$ bị chặn thì có $N(n)$ họ con đếm được của $\mathcal{F}$, mỗi họ con gồm các hình cầu rời nhau, và tất cả các hình cầu này cùng nhau phủ $A$.
2. Nếu $A$ không bị chặn thì điều tương tự đúng với $2 N(n)$ họ con.
:::

::: proof
*Kế hoạch.* Ta chọn lần lượt từng hình cầu, luôn với bán kính gần như lớn nhất trong số các tâm chưa được phủ. Khi đó không tâm nào đã chọn nằm trong một hình cầu trước nó. Vậy chỉ một số bị chặn các hình cầu trước có thể giao với một hình cầu mới, và ta có thể xếp các hình cầu vào các họ như tô màu.

*Bước 1: cách chọn.* Với mỗi $x \in A$, chọn một hình cầu $\overline{B}(x, r(x))$ của $\mathcal{F}$. Nếu một tâm có nhiều hình cầu thì hình cầu nào cũng được. Cho $A_1 = A$ bị chặn và khác rỗng. Chừng nào $A_j \ne \varnothing$, đặt $M_j = \sup_{A_j} r$, chọn $x_j \in A_j$ với $r_j = r(x_j) > \frac45 M_j$, và đặt $A_{j+1} = A_j \setminus \overline{B}(x_j, r_j)$. Ta viết $\overline{B}_j$ cho $\overline{B}(x_j, r_j)$. Với $i < j$, tâm $x_j$ không nằm trong $\overline{B}_i$, và $r_j \le M_j \le M_i$, nên
$$ |x_i - x_j| > r_i , \qquad r_j < \tfrac54 r_i \qquad \text{với } i < j . $$ {#eq:hcov-choice}

*Bước 2: các hình cầu đã chọn phủ $A$.* Điều này đúng nếu việc chọn dừng lại. Nếu nó không dừng, hãy xét các hình cầu $\overline{B}(x_i, \frac49 r_i)$. Với $i < j$, ta có $\frac49 (r_i + r_j) < \frac49 \cdot \frac94 r_i = r_i < |x_i - x_j|$, nên các hình cầu này rời nhau. Chúng nằm trong một tập bị chặn, nên $\sum_i r_i^n < \infty$ và $r_i \to 0$. Khi đó cũng có $M_j < \frac54 r_j \to 0$. Một điểm $x \in A$ mà không hình cầu nào phủ sẽ nằm trong mọi $A_j$, và khi đó $0 < r(x) \le M_j$ với mọi $j$. Điều này không thể xảy ra.

*Bước 3: ít hình cầu trước giao với một hình cầu mới* (@fig:hcov-besicovitch). Cố định $k$, và gọi $I$ là tập các $i < k$ có $\overline{B}_i \cap \overline{B}_k \ne \varnothing$. Ta khẳng định rằng $I$ có không quá $9^n - 1$ phần tử. Hãy tịnh tiến và co giãn hình vẽ sao cho $x_k = 0$ và $r_k = 1$. Theo @eq:hcov-choice, mỗi $i \in I$ có $r_i > \frac45$ và $r_i < |x_i| \le r_i + 1$. Các tâm ở xa được kéo về mặt cầu bán kính $2$: đặt $y_i = x_i$ nếu $|x_i| \le 2$, và $y_i = 2 x_i / |x_i|$ trong trường hợp khác. Khi đó $|y_i| > \frac45$. Ta chứng minh rằng $|y_i - y_j| > \frac12$ với hai phần tử khác nhau $i$ và $j$ của $I$.

- Cho $|x_i|, |x_j| \le 2$. Khi đó $|y_i - y_j| = |x_i - x_j|$ lớn hơn một trong hai bán kính, nên nó lớn hơn $\frac45$.
- Cho $|x_i| \le 2 < |x_j|$. Ở đây $|x_j| - 2 \le r_j - 1$, nên $|y_i - y_j| \ge |x_i - x_j| - (|x_j| - 2) \ge |x_i - x_j| - r_j + 1$. Nếu $j < i$ thì $|x_i - x_j| > r_j$, và cận này lớn hơn $1$. Nếu $i < j$ thì $|x_i - x_j| > r_i$ và $r_j < \frac54 r_i$. Cận này lớn hơn $1 - \frac14 r_i > \frac12$, vì $r_i < |x_i| \le 2$.
- Cho $2 < |x_i| \le |x_j|$. Đặt $\rho = |x_i|$. Điểm $z = \rho x_j / |x_j|$ có $|y_i - y_j| = \frac2\rho |x_i - z|$ và $|x_i - z| \ge |x_i - x_j| - |x_j| + \rho$. Nếu $j < i$ thì $|x_i - x_j| > r_j \ge |x_j| - 1$. Vậy $|x_i - z| > \rho - 1$ và $|y_i - y_j| > 2 - \frac2\rho > 1$. Nếu $i < j$ thì $|x_i - x_j| > r_i$ và $|x_j| \le r_j + 1 < \frac54 r_i + 1$. Vậy $|x_i - z| > \rho - 1 - \frac14 r_i > \frac34 \rho - 1$, và $|y_i - y_j| > \frac32 - \frac2\rho > \frac12$.

Vậy các điểm $y_i$ với $i \in I$ và điểm $0$ cách nhau những khoảng lớn hơn $\frac12$. Các hình cầu bán kính $\frac14$ quanh chúng rời nhau, và chúng nằm trong hình cầu bán kính $\frac94$ quanh $0$. Hãy so sánh các thể tích: có không quá $(\frac94)^n / (\frac14)^n = 9^n$ điểm như vậy.

*Bước 4: các họ.* Hãy đi qua các hình cầu đã chọn theo thứ tự của chúng. Xếp $\overline{B}_k$ vào họ đầu tiên trong $9^n$ họ không có hình cầu nào giao với $\overline{B}_k$. Theo bước 3, có một họ như vậy. Điều này chứng minh phần 1.

*Bước 5: các tập không bị chặn.* Với $l = 0, 1, 2, \dots$, áp dụng phần 1 cho các điểm của $A$ có $2Rl \le |x| < 2R(l + 1)$. Các hình cầu có tâm trong các lớp vỏ $l$ và $l' \ge l + 2$ rời nhau, vì các tâm của chúng cách nhau một khoảng lớn hơn $2R$. Vậy các họ thứ nhất của mọi $l$ chẵn hợp lại thành một họ các hình cầu rời nhau, và cứ thế. Điều này cho $9^n$ họ với các $l$ chẵn và $9^n$ họ với các $l$ lẻ.
:::

Số $9^n$ lớn hơn nhiều so với mức cần thiết. Trong số chiều $1$, hai họ là đủ cho một tập hữu hạn các tâm (@exr:hcov-besicovitch-line). Nhưng mọi cận đều phải tăng như lũy thừa của một số lớn hơn $1$ (@exr:hcov-many-balls). Chứng minh chỉ dùng các quy tắc của một chuẩn, nên nó cũng dùng được cho các hình lập phương (@exr:hcov-cubes).

::: figure fig:hcov-besicovitch {fig=n20-hcov-besicovitch width=0.95}
Bước 3 của chứng minh. Hình tròn tô đậm là hình cầu mới $\overline{B}_k$, co giãn về bán kính $1$. (a) Các hình cầu trước giao với nó. Không tâm nào nằm trong một hình cầu trước nó. (b) Các điểm $y_i$: các tâm ở xa hơn $2$ được kéo về đường tròn bán kính $2$. Góc được đánh dấu thuộc về hai tâm ở xa.
:::

::: example ex:hcov-eight-intervals (Tám đoạn)
Lấy tám điểm trên đường thẳng, mỗi điểm có một đoạn quanh nó.

| Tâm | $1$ | $2$ | $3$ | $4$ | $6$ | $7$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Bán kính | $1.0$ | $1.2$ | $0.6$ | $2.0$ | $1.9$ | $0.5$ | $1.6$ | $1.0$ |

Bán kính lớn nhất là $2$, nên đoạn thứ nhất là $[2, 6]$. Nó phủ các tâm $2$, $3$, $4$ và $6$. Trong số còn lại, tâm $9$ có bán kính lớn nhất, và đoạn $[7.4, 10.6]$ phủ $9$ và $10$. Sau đó đến tâm $1$ với $[0, 2]$, và cuối cùng là $7$ với $[6.5, 7.5]$. Đoạn thứ ba giao với đoạn thứ nhất, và đoạn thứ tư giao với đoạn thứ hai. Vậy các họ là $\{ [2, 6], [7.4, 10.6] \}$ và $\{ [0, 2], [6.5, 7.5] \}$. Một họ thì không đủ. Chỉ có $[2, 6]$ chứa tâm $4$, và cả hai đoạn chứa $1$ đều giao với nó.
:::

@fig:hcov-colors cho thấy các họ trong mặt phẳng. Cận của chứng minh ở đó là $81$, và hình vẽ cần bốn họ.

::: figure fig:hcov-colors {fig=n20-hcov-colors width=0.95}
Cách chọn của chứng minh cho $60$ tâm ngẫu nhiên trong một hình vuông, mỗi tâm có một hình tròn. Các hình tròn đã chọn được vẽ với sắc độ của họ chứa chúng, và các hình tròn của cùng một họ rời nhau. Các chấm là $60$ tâm.
:::

::: pitfall pit:hcov-centers (Các tâm là quan trọng)
Việc mỗi điểm của $A$ nằm trong một hình cầu nào đó của $\mathcal{F}$ là chưa đủ. Với một vectơ đơn vị $u \in \mathbb{R}^2$, gọi $\overline{B}_u$ là hình tròn đóng tâm $u$ bán kính $1$, và gọi $A$ là đường tròn bán kính $2$ quanh $0$. Hình tròn $\overline{B}_u$ chứa điểm $2u$ và không chứa điểm nào khác của $A$. Vậy ta cần mọi hình tròn, nhưng hai hình tròn bất kỳ trong số đó có điểm chung $0$. Một số đếm được các họ không bao giờ là đủ.
:::

## Lấp đầy một tập cho một độ đo tổng quát

Bây giờ ta có thể chứng minh @lem:hcov-fill cho mọi độ đo Radon. Ta thậm chí có thể định trước những hình cầu mà ta muốn dùng.

::: theorem thm:hcov-fill-radon (Lấp đầy cho một độ đo Radon)
Cho $\mu$ là một độ đo Radon trên một tập mở $\Omega \subset \mathbb{R}^n$, và cho $A \subset U \subset \Omega$ với $U$ mở và $A$ bất kỳ. Cho $\mathcal{F}$ là một họ các hình cầu đóng có tâm trong $A$, và giả sử mỗi điểm của $A$ là tâm của các hình cầu của $\mathcal{F}$ có bán kính nhỏ tùy ý. Khi đó có một số đếm được các hình cầu rời nhau $\overline{B}_j \in \mathcal{F}$ với $\overline{B}_j \subset U$ và $\mu ( A \setminus \bigcup_j \overline{B}_j ) = 0$.
:::

::: proof
*Bước 1.* Cho $0 < \mu(A) < \infty$ và $N = 2 \cdot 9^n$. Các hình cầu của $\mathcal{F}$ nằm trong $U$ và có bán kính không quá $1$ vẫn thỏa mãn giả thiết. Theo @thm:hcov-besicovitch, một số trong chúng tạo thành $N$ họ gồm các hình cầu rời nhau, cùng nhau phủ $A$. Vậy một họ $\mathcal{G}$ phủ một phần của $A$ có độ đo ngoài ít nhất là $\frac1N \mu(A)$. Với các tập Borel rời nhau $B$, tổng của các số $\mu(A \cap B)$ là độ đo của hợp. Vậy hữu hạn hình cầu của $\mathcal{G}$ phủ một phần có độ đo ít nhất là $\frac{1}{2N} \mu(A)$. Gọi $F$ là hợp của các hình cầu này. Nó đóng, và $\mu(A \setminus F) \le ( 1 - \frac1{2N} ) \mu(A)$.

*Bước 2.* Lặp lại bước 1 với $A \setminus F$ thay cho $A$ và tập mở $U \setminus F$ thay cho $U$. Các hình cầu mới rời với các hình cầu cũ. Sau $k$ vòng, phần còn lại của $A$ có độ đo không quá $(1 - \frac{1}{2N})^k \mu(A)$, và số này tiến tới $0$. Nếu sau một vòng nào đó phần còn lại là một tập có độ đo không thì ta dừng.

*Bước 3.* Cho $\mu(A) = \infty$. Hàm $f(x) = \max \big( |x|, 1/\operatorname{dist}(x, \mathbb{R}^n \setminus \Omega) \big)$, với $f(x) = |x|$ khi $\Omega = \mathbb{R}^n$, liên tục trên $\Omega$, và các tập $\{ f \le t \}$ compact. Vậy chúng có độ đo hữu hạn, và chỉ một số đếm được các tập rời nhau $\{ f = t \}$ có thể có độ đo dương. Chọn $0 = t_0 < t_1 < t_2 < \dots$ với $t_i \to \infty$ và $\mu(\{ f = t_i \}) = 0$ với $i \ge 1$. Áp dụng hai bước đầu cho $A$ và $U$ trong tập mở $\{ f < t_1 \}$ và trong mỗi tập mở $\{ t_{i-1} < f < t_i \}$ với $i \ge 2$.
:::

::: check chk:hcov-besicovitch
1. Hai hình cầu đóng có cùng bán kính, và không tâm nào nằm trong hình cầu kia. Cả hai đều chứa $0$. Chứng tỏ rằng từ $0$, các tâm của chúng được nhìn dưới một góc lớn hơn $60$ độ.
2. Trong ví dụ với tám đoạn, cho phép chứng minh lấy bất kỳ bán kính nào lớn hơn $\frac45$ của bán kính lớn nhất. Những tâm nào có thể đứng đầu?
3. Chứng minh của @thm:hcov-fill-radon dùng việc các hình cầu đóng ở đâu?
:::
