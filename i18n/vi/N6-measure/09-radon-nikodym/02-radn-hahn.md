---
title: Phân tích Hahn
source: content/N6-measure/09-radon-nikodym/02-radn-hahn.md
source_hash: "1e230456"
translator: agent
reviewed_by: ""
---

Với $\nu = f \cdot \mu$, không gian tách thành tập dương $\{f \ge 0\}$ và tập âm $\{f < 0\}$. @fig:radn-hahn vẽ một cách tách như vậy trong mặt phẳng. Định lý Hahn nói rằng mọi độ đo có dấu đều tách được theo cách này, dù không có sẵn mật độ nào.

::: figure fig:radn-hahn {fig=n6-radn-hahn width=0.95}
Độ đo có dấu $\nu = f \cdot m_2$ trên $[-1, 1]^2$, với $f = R(\theta) - r$ trong tọa độ cực và $R(\theta) = 0.55 + 0.15 \cos 3\theta$. Trái: tập dương $P = \{r \le R(\theta)\}$, với $\nu(P) \approx 0.194$, và tập âm $N$, với $\nu(N) \approx -1.054$. Phải: một hình tròn $A$ với $\nu(A) \approx -0.020$. Phần của nó trong $P$ có giá trị lớn hơn: $\nu(A \cap P) \approx 0.023$.
:::

::: theorem thm:radn-hahn (Phân tích Hahn)
Cho $\nu$ là một độ đo có dấu trên $(X, \mathcal{A})$. Có một tập dương $P$ sao cho $N = X \setminus P$ là một tập âm. Nếu $P'$ và $N' = X \setminus P'$ là một cặp khác như vậy, thì $P \setminus P'$ và $P' \setminus P$ là các tập không đối với $\nu$.
:::

Cặp $(P, N)$ là một **phân tích Hahn** của $\nu$. Chứng minh tìm $P$ như một tập có giá trị $\nu$ lớn nhất.

::: proof
Đặt $s = \sup \{\nu(A) : A \in \mathcal{A}\}$. Khi đó $s \ge \nu(\emptyset) = 0$. Việc $s < \infty$ cần một lập luận riêng, mà @exr:radn-hahn-proof đưa ra. Ở đây ta dùng nó. Với mọi $A, B \in \mathcal{A}$, $\nu(A \cup B) \le s$, nên
$$ \nu(A \cap B) = \nu(A) + \nu(B) - \nu(A \cup B) \ge \nu(A) + \nu(B) - s . $$ {#eq:radn-meet}
Lấy $A_k \in \mathcal{A}$ với $\nu(A_k) > s - 2^{-k}$. Cố định $n$. Theo @eq:radn-meet và quy nạp theo $j \ge n$, $\nu(A_n \cap \dots \cap A_j) \ge s - 2^{-n} - \dots - 2^{-j} > s - 2^{1 - n}$. Các tập này giảm tới $B_n = \bigcap_{k \ge n} A_k$, nên tính liên tục từ trên cho $\nu(B_n) \ge s - 2^{1 - n}$. Các tập $B_n$ tăng tới một tập $P$, và tính liên tục từ dưới cho $\nu(P) \ge s$. Vậy $\nu(P) = s$.

Nếu có $E \subseteq P$ với $\nu(E) < 0$, thì $\nu(P \setminus E) = s - \nu(E) > s$. Nếu có $E \subseteq N$ với $\nu(E) > 0$, thì $\nu(P \cup E) = s + \nu(E) > s$. Cả hai đều không thể, nên $P$ là tập dương và $N$ là tập âm.

Về tính duy nhất, $P \setminus P' = P \cap N'$ là tập con của tập dương $P$ và của tập âm $N'$. Nên mọi tập đo được $E \subseteq P \setminus P'$ có $\nu(E) \ge 0$ và $\nu(E) \le 0$. Điều tương tự đúng cho $P' \setminus P$.
:::

Vậy tập dương $P$ cho giá trị lớn nhất của $\nu$, và $N$ cho giá trị nhỏ nhất. Trên một tập hữu hạn điều này không cần giới hạn.

::: algorithm alg:radn-hahn (Phân tích Hahn trên một tập hữu hạn)
1. cho các khối lượng $w_1, \dots, w_n$ của một độ đo có dấu trên $\{1, \dots, n\}$
2. đặt $P = \{i : w_i > 0\}$ và $s = \sum_{i \in P} w_i$
3. trả về $P$, phần bù $N$ của nó và giá trị lớn nhất $s$
:::

```go file=examples/N6/radon/radon.go region=hahn
pos = make([]bool, len(w))
for i, x := range w {
    if x > 0 { // the point i is in P
        pos[i] = true
        top += x
    }
}
return pos, top
```

Mỗi tập con $A$ có $\nu(A) = \sum_{i \in A} w_i \le \sum_{i \in P} w_i$. Các phép thử so sánh $s$ với tổng lớn nhất trong tất cả $2^n$ tổng, với các khối lượng ngẫu nhiên và $n \le 16$. Một điểm có $w_i = 0$ có thể vào $P$ hoặc vào $N$, nên phân tích không duy nhất, đúng như định lý cho phép.

Với $\nu = f \cdot \mu$, cặp $\{f \ge 0\}$, $\{f < 0\}$ là một phân tích Hahn. Một phân tích khác là $\{f > 0\}$, $\{f \le 0\}$. Chúng khác nhau bởi tập $\{f = 0\}$, là tập không đối với $\nu$.

::: check chk:radn-hahn
1. Tìm một phân tích Hahn của $\nu = \delta_0 - 2 \delta_1 + \frac12 \delta_2$ trên $\mathcal{B}(\mathbb{R})$, và giá trị lớn nhất của $\nu$.
2. Với $\nu = f \cdot m$, $f(x) = \pi \cos \pi x + \frac12$ trên $[0, 3]$, tập nào cho giá trị lớn nhất của $\nu$, và giá trị đó là bao nhiêu?
3. Chứng minh dùng việc $\nu$ cộng tính đếm được, chứ không chỉ cộng tính hữu hạn, ở chỗ nào?
:::
