---
title: "Định lý Ryll-Nardzewski"
source: content/F8-model-theory/08-omitting-types/06-omty-ryll-nardzewski.md
source_hash: "68ab8253"
translator: agent
reviewed_by: ""
---

Cantor đã chứng minh rằng $(\mathbb{Q}, <)$ là thứ tự trù mật đếm được duy nhất không có điểm đầu mút, sai khác một đẳng cấu. **Định lý Ryll-Nardzewski** tìm ra lý do ở các kiểu: một lý thuyết đầy đủ trong một ngôn ngữ đếm được có một mô hình đếm được duy nhất khi và chỉ khi lý thuyết ấy có hữu hạn kiểu theo mỗi số biến. Sau đó ta đếm các kiểu của một số lý thuyết bằng một chương trình.

## Định lý

Một lý thuyết là $\aleph_0$-phạm trù nếu lý thuyết ấy có đúng một mô hình vô hạn đếm được, sai khác một đẳng cấu (một [[categorical-theory|lý thuyết phạm trù]] ở cỡ $\aleph_0$). Với một cấu trúc $\mathfrak{M}$, nhóm $\operatorname{Aut}(\mathfrak{M})$ tác động lên $M^n$, và *quỹ đạo* của $a$ là tập các bộ $\sigma(a)$ với $\sigma \in \operatorname{Aut}(\mathfrak{M})$.

::: theorem thm:omty-ryll-nardzewski (Ryll-Nardzewski)
Cho $\mathcal{L}$ là một ngôn ngữ đếm được và cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ có mô hình vô hạn. Các phát biểu sau tương đương.

1. Lý thuyết $T$ là $\aleph_0$-phạm trù.
2. Tập $S_n(T)$ hữu hạn với mỗi $n \geq 1$.
3. Mỗi kiểu trong mỗi $S_n(T)$ là cô lập.
4. Với mỗi $n \geq 1$, chỉ có hữu hạn $\mathcal{L}$-công thức theo $x_1, \dots, x_n$, sai khác tương đương modulo $T$.
5. Có một mô hình đếm được $\mathfrak{M}$ của $T$ sao cho $\operatorname{Aut}(\mathfrak{M})$ có hữu hạn quỹ đạo trên $M^n$ với mỗi $n \geq 1$.
:::

::: proof
Mọi mô hình của $T$ đều vô hạn, vì $T$ đầy đủ và có một mô hình vô hạn.

*Từ 1 suy ra 3.* Cho $p \in S_n(T)$. Một mô hình nào đó của $T$ thực hiện $p$ bằng một bộ $a$, và theo @thm:mstr-downward, mô hình ấy có một cấu trúc con sơ cấp đếm được chứa $a$. Nếu $p$ không cô lập, thì theo @thm:omty-omitting-types có một mô hình đếm được bỏ qua $p$. Hai mô hình đếm được này không đẳng cấu với nhau.

*Từ 3 suy ra 2.* Giả sử $S_n(T)$ vô hạn, và cho $\theta_p$ cô lập $p$ với mỗi $p \in S_n(T)$. Đặt $\Sigma = \{\neg \theta_p : p \in S_n(T)\}$. Một phần hữu hạn của $\Sigma$ chỉ nhắc đến hữu hạn kiểu $p$, và một bộ thực hiện một kiểu $q$ khác các kiểu ấy thỏa mãn phần này, vì một nghiệm của $\theta_p$ thực hiện $p$. Vậy $\Sigma$ là một kiểu bộ phận của $T$, và theo tính compact, một bộ $a$ của một mô hình nào đó thực hiện $\Sigma$. Khi đó $a$ không thỏa mãn $\theta_{\operatorname{tp}(a)}$, nhưng $\theta_{\operatorname{tp}(a)} \in \operatorname{tp}(a)$, và ta gặp một mâu thuẫn.

*Từ 2 suy ra 4.* Nếu $[\varphi] = [\psi]$, thì $T \models \forall x \, (\varphi \leftrightarrow \psi)$. Nếu không như vậy, có một bộ thỏa mãn một trong hai công thức mà không thỏa mãn công thức kia, và kiểu của bộ ấy thuộc một trong hai tập mà không thuộc tập kia. Một tập hữu hạn có hữu hạn tập con.

*Từ 4 suy ra 3.* Cho $p \in S_n(T)$, cho $\varphi_1, \dots, \varphi_k \in p$ chứa một công thức của mỗi lớp công thức có phần chung với $p$, và đặt $\theta = \varphi_1 \wedge \dots \wedge \varphi_k$. Khi đó $\theta \in p$, nên $T \cup \{\exists x \, \theta\}$ có một mô hình. Mỗi $\psi \in p$ tương đương modulo $T$ với một $\varphi_i$ nào đó, nên $T \models \forall x \, (\theta \to \psi)$. Do đó $\theta$ cô lập $p$.

*Từ 3 suy ra 1 và 5.* Theo phát biểu 3, mỗi mô hình của $T$ là nguyên tử. Khi đó hai mô hình đếm được đẳng cấu với nhau theo phần 3 của @thm:omty-prime-atomic, nên $T$ là $\aleph_0$-phạm trù. Cho $\mathfrak{M}$ là một mô hình đếm được, và cho $a, b \in M^n$ có cùng kiểu. Ánh xạ $a \mapsto b$ là sơ cấp bộ phận, và cũng theo phần ấy, ánh xạ này mở rộng được thành một tự đẳng cấu của $\mathfrak{M}$. Vậy các quỹ đạo trên $M^n$ là các tập gồm những bộ thực hiện cùng một kiểu, và có nhiều nhất $\lvert S_n(T) \rvert$ quỹ đạo. Ta đã chứng minh phát biểu 2 từ phát biểu 3, nên số này hữu hạn.

*Từ 5 suy ra 2.* Gọi $O_1, \dots, O_k$ là các quỹ đạo trên $M^n$. Một tự đẳng cấu bảo toàn mọi công thức, nên mỗi quỹ đạo nằm trong tập các bộ thực hiện một kiểu. Cho $p \in S_n(T)$, và giả sử $\mathfrak{M}$ bỏ qua $p$. Chọn $a_i \in O_i$ và $\theta_i \in p$ thỏa mãn $\mathfrak{M} \models \neg \theta_i(a_i)$. Khi đó $\neg \theta_i$ đúng trên toàn bộ $O_i$. Với $\theta = \theta_1 \wedge \dots \wedge \theta_k \in p$, ta được $\mathfrak{M} \models \neg \exists x \, \theta$. Nhưng $\exists x \, \theta \in T$, vì $p$ được thực hiện trong một mô hình nào đó và $T$ đầy đủ. Vậy $\mathfrak{M}$ thực hiện mỗi kiểu, và $\lvert S_n(T) \rvert \leq k$.
:::

Chứng minh này cho ta nhiều hơn. Nếu $T$ là $\aleph_0$-phạm trù, thì mô hình đếm được $\mathfrak{M}$ của $T$ vừa nguyên tố vừa bão hòa, và $\lvert S_n(T) \rvert$ là số quỹ đạo của $\operatorname{Aut}(\mathfrak{M})$ trên $M^n$. Với một lý thuyết nhỏ, Mục 8.5 đã đặt mỗi mô hình đếm được vào giữa mô hình nguyên tố và mô hình bão hòa. Hai mô hình này đẳng cấu với nhau khi và chỉ khi $T$ là $\aleph_0$-phạm trù. Thật vậy, giả sử hai mô hình này đẳng cấu với nhau. Mô hình bão hòa thực hiện mỗi kiểu trong mỗi $S_n(T)$, và mô hình nguyên tố là nguyên tử. Vậy mỗi kiểu là cô lập, và $T$ là $\aleph_0$-phạm trù theo định lý trên.

::: example ex:omty-not-categorical (Các lý thuyết không phải là $\aleph_0$-phạm trù)
Lý thuyết của $(\mathbb{Z}, S)$ có vô hạn $2$-kiểu: các công thức $y = S^k(x)$ với $k \in \mathbb{Z}$ thuộc các kiểu khác nhau. Vậy lý thuyết này không phải là $\aleph_0$-phạm trù, và quả thật $\mathbb{Z}$ và $\mathbb{Z} + \mathbb{Z}$ là hai mô hình đếm được. Lý thuyết $\operatorname{ACF}_0$ có vô hạn $1$-kiểu: một kiểu cho mỗi đa thức bất khả quy trên $\mathbb{Q}$, sai khác một nhân tử hằng, và kiểu tổng quát. Số học đúng có các kiểu của $0, 1, 2, \dots$.
:::

## Đếm các kiểu

Với nhiều lý thuyết $\aleph_0$-phạm trù, ta có thể đếm các kiểu. Cho $a = (a_1, \dots, a_n)$ là một bộ trong một mô hình. *Mẫu* của $a$ là phân hoạch của $\{1, \dots, n\}$ thành các lớp của quan hệ $a_i = a_j$. Nếu mẫu có $k$ lớp, cho $b \in M^k$ liệt kê các phần tử khác nhau của $a$ theo thứ tự của vị trí đầu tiên của chúng trong $a$. Mẫu và $\operatorname{tp}(b)$ xác định $\operatorname{tp}(a)$, vì một công thức về $a$ là một công thức về $b$ trong đó một số biến được cho bằng nhau. Ngược lại, $\operatorname{tp}(a)$ xác định mẫu và $\operatorname{tp}(b)$. Số phân hoạch của $\{1, \dots, n\}$ thành $k$ lớp là số Stirling loại hai $S(n, k)$. Vậy
$$ \lvert S_n(T) \rvert = \sum_{k=1}^{n} S(n, k) \cdot P(k) , $$
trong đó $P(k)$ là số các kiểu của $k$ phần tử khác nhau. Ta gọi các kiểu này là các *mảnh*.

::: algorithm alg:omty-count-types (Đếm các kiểu)
Đầu vào: $n \geq 1$ và các số mảnh $P(1), \dots, P(n)$. Đầu ra: $\lvert S_n(T) \rvert$.

1. Tính $S(n, k)$ với $k \leq n$ theo $S(0, 0) = 1$, $S(m, 0) = 0$ với $m \geq 1$, và $S(m, j) = j \, S(m-1, j) + S(m-1, j-1)$.
2. Trả về tổng của các tích $S(n, k) \, P(k)$ với $k = 1, \dots, n$.
:::

Công thức đệ quy này đúng vì điểm $m$ hoặc tự tạo thành một lớp riêng, hoặc nhập vào một trong $j$ lớp của một phân hoạch của $m - 1$ điểm còn lại. Gói `types` tính tổng này bằng các số nguyên chính xác.

```go file=examples/F8/types/omty_count.go region=count
total := new(big.Int)
for k := 1; k <= n; k++ {
    term := new(big.Int).Mul(Stirling(n, k), pieces(k))
    total.Add(total, term)
}
return total
```

Phép đếm này đúng khi hai điều kiện sau được thỏa mãn: mảnh xác định kiểu, một tính chất suy ra từ phép khử lượng từ, và mỗi mảnh xuất hiện trong một mô hình nào đó. Ta kiểm tra cả hai điều kiện cho bốn lý thuyết.

1. *Các thứ tự trù mật.* Theo @thm:dfn-dlo-qe, một kiểu của $k$ phần tử khác nhau được xác định bởi thứ tự của các phần tử ấy, và mỗi thứ tự trong số $k!$ thứ tự đều xuất hiện trong $\mathbb{Q}$. Các số đếm là $1, 3, 13, 75, 541, 4683$ với $n = 1, \dots, 6$. @fig:omty-counts cho thấy $13$ kiểu với $n = 3$.
2. *Các tập vô hạn.* Theo @thm:qelm-examples, có một mảnh với mỗi $k$. Các số đếm là số các phân hoạch của $\{1, \dots, n\}$: $1, 2, 5, 15, 52$.
3. *Đồ thị ngẫu nhiên.* Chương 9 chứng minh rằng lý thuyết của đồ thị này có tính chất khử lượng từ và mỗi đồ thị hữu hạn xuất hiện trong đồ thị này. Vậy các mảnh là $2^{k(k-1)/2}$ đồ thị trên $\{1, \dots, k\}$, và các số đếm là $1, 3, 15, 127, 1895$.
4. *Các không gian vectơ trên $\mathbb{F}_q$.* Cho $T$ là lý thuyết các không gian vectơ vô hạn trên $\mathbb{F}_q$ trong ngôn ngữ $\mathcal{L}_{\mathbb{F}_q}$ của Chương 4. Ở đây ngôn ngữ có các ký hiệu hàm, và chỉ mẫu thôi thì chưa đủ. Theo @thm:qelm-examples, kiểu của $a$ được xác định bởi không gian các hệ thức $W_a = \{\lambda \in \mathbb{F}_q^n : \lambda_1 a_1 + \dots + \lambda_n a_n = 0\}$. Mỗi không gian con $W$ của $\mathbb{F}_q^n$ đều xuất hiện: ta lấy ảnh của các vectơ đơn vị trong $\mathbb{F}_q^n / W$, nằm trong một không gian vô hạn. Vậy $\lvert S_n(T) \rvert$ là số các không gian con của $\mathbb{F}_q^n$. Với $q = 2$ ta được $2, 5, 16, 67, 374$, và với $q = 3$ ta được $2, 6, 28, 212, 2664$. Chương trình tìm ra cùng các số ấy bằng hai cách: bằng tổng ở trên, với các mảnh là các không gian con của $\mathbb{F}_q^k$ không chứa $e_i - e_j$ nào, và bằng tổng của các hệ số nhị thức Gauss.

::: figure fig:omty-counts {fig=f8-omty-counts width=0.9}
Tất cả $13$ kiểu của ba phần tử trong một thứ tự trù mật. Các điểm ở cùng một mức là bằng nhau, và mức cao hơn thì lớn hơn. Sáu kiểu có ba phần tử khác nhau, sáu kiểu có hai, và một kiểu có một phần tử duy nhất. Đó là tổng $S(3, 1) \cdot 1 + S(3, 2) \cdot 2 + S(3, 3) \cdot 6 = 1 + 6 + 6$.
:::

::: check chk:omty-ryll-nardzewski

1. Dùng định lý để chỉ ra rằng lý thuyết của một quan hệ tương đương có hai lớp, cả hai đều vô hạn, là $\aleph_0$-phạm trù. Lý thuyết này có bao nhiêu $2$-kiểu?
2. Vì sao lý thuyết của $(\mathbb{Q}, <)$ với một hằng cho mỗi số nguyên không phải là $\aleph_0$-phạm trù? Đếm các $1$-kiểu của lý thuyết này.
3. Tính $\lvert S_4(T) \rvert$ đối với các thứ tự trù mật từ $S(4, k) = 1, 7, 6, 1$.
:::
