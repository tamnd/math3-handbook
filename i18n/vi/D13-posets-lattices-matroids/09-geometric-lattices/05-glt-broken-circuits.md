---
title: "Mạch khuyết"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/05-glt-broken-circuits.md
source_hash: "06ae57e7"
translator: agent
reviewed_by: ""
---

@sec:glt-characteristic cho các hệ số $w_k$ của $\chi(M, t)$ dưới dạng các tổng có dấu của các giá trị Möbius. Mục này đếm trực tiếp $\lvert w_k \rvert$. Xếp các phần tử thành một hàng, và bỏ phần tử nhỏ nhất khỏi mỗi mạch. Khi đó $\lvert w_k \rvert$ là số tập có $k$ phần tử không chứa mảnh nào trong số các mảnh còn lại đó. Với $K_4$, các số đếm là $1, 6, 11, 6$.

## Định nghĩa

Trong mục này, $M$ là một matroid có hạng $r$ trên một tập hữu hạn $E$, và $<$ là một thứ tự toàn phần trên $E$. Với $A \subseteq E$ và $e \in E$, ta đặt $A_{>e} = \{ a \in A : a > e \}$.

::: definition def:glt-broken-circuit (Mạch khuyết) {lean="none: Mathlib has no broken circuits; planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $C$ là một mạch của $M$ (@def:mtd-circuit), và cho $c$ là phần tử nhỏ nhất của $C$. Tập $C \setminus \{c\}$ là một **mạch khuyết** của $M$ đối với thứ tự đó. Một tập $A \subseteq E$ là một *tập NBC* nếu nó không chứa mạch khuyết nào. Ta viết $N_k$ cho số tập NBC có $k$ phần tử.
:::

Các chữ cái NBC là viết tắt của cụm từ tiếng Anh “no broken circuit” (không có mạch khuyết). Còn Stanley thì bỏ phần tử lớn nhất của mỗi mạch [@stanley2007, Definition 4.10]. Đảo ngược thứ tự, thì quy ước này trở thành quy ước kia. Vậy mỗi kết quả dưới đây đúng cho cả hai quy ước.

Hai trường hợp đặc biệt. Nếu $M$ có một [[matroid-loop|phần tử khuyên]] $\ell$, thì $\{\ell\}$ là một mạch, tập rỗng là một mạch khuyết, và không tập nào là tập NBC. Nếu $M$ không có mạch nào, thì không có mạch khuyết nào, và mọi tập đều là tập NBC.

Mỗi tập NBC đều độc lập. Thật vậy, một tập phụ thuộc chứa một mạch $C$, nên nó chứa mạch khuyết của $C$. Nói riêng, $N_k = 0$ với $k > r$.

::: example ex:glt-k4-broken (Các mạch khuyết của $K_4$)
Gọi tên các cạnh của $K_4$ theo hai đầu mút của chúng, và sắp thứ tự chúng là $12 < 13 < 14 < 23 < 24 < 34$. Các mạch của $M(K_4)$ là bốn tam giác và ba chu trình độ dài 4 (@ex:mtd-k4-circuits). Các cạnh nhỏ nhất của các tam giác là $12, 12, 13, 23$, và các tam giác cho các mạch khuyết
$$ \{13, 23\}, \quad \{14, 24\}, \quad \{14, 34\}, \quad \{24, 34\} . $$
Mỗi chu trình độ dài 4 cho một mạch khuyết có ba cạnh, và mỗi mạch khuyết đó chứa một trong bốn cặp trên: $\{14, 23, 34\} \supseteq \{14, 34\}$, $\{13, 24, 34\} \supseteq \{24, 34\}$ và $\{14, 23, 24\} \supseteq \{14, 24\}$. Vậy một tập là tập NBC khi và chỉ khi nó không chứa cặp nào trong bốn cặp đó. @fig:glt-broken cho thấy bốn cặp này.

Bây giờ ta đếm. Tập rỗng và sáu cạnh là các tập NBC. Trong 15 cặp, chỉ có bốn cặp không phải là tập NBC, nên còn lại 11 cặp là tập NBC. Cạnh $12$ không nằm trong mạch khuyết nào. Trong số các cặp gồm hai cạnh lấy từ năm cạnh còn lại, các tập NBC là
$$ \{13, 14\}, \ \{13, 24\}, \ \{13, 34\}, \ \{14, 23\}, \ \{23, 24\}, \ \{23, 34\} . $$
Một phép kiểm tra ngắn cho thấy không có ba cạnh nào trong năm cạnh đó có cả ba cặp của chúng nằm trong danh sách này. Vậy các tập NBC có ba cạnh là sáu tập gồm cạnh $12$ và một trong các cặp này. Các số đếm là $N = (1, 6, 11, 6)$. Sai khác về dấu, đó là các hệ số của $(t - 1)(t - 2)(t - 3)$ trong @eq:glt-k4-poly.
:::

::: figure fig:glt-broken {fig=d13-glt-broken width=0.95}
Bên trái: $K_4$ với sáu cạnh được gọi tên theo hai đầu mút, theo thứ tự $12 < 13 < 14 < 23 < 24 < 34$. Bên phải: bốn bản sao, mỗi bản ứng với một tam giác. Trong mỗi bản sao, cạnh nhỏ nhất của tam giác là nét đứt, và hai cạnh còn lại của tam giác là nét đậm. Hai cạnh nét đậm lập thành một mạch khuyết, có tên ghi bên dưới. Các cạnh nằm ngoài tam giác có màu nhạt.
:::

## Định lý

Ví dụ trên không phải là ngẫu nhiên. Stanley chứng minh định lý tiếp theo bằng các nhãn trên các xích tối đại của $L(M)$ [@stanley2007, Theorem 4.12]. Còn chứng minh dưới đây thì ghép cặp các tập.

::: theorem thm:glt-broken-circuits (Định lý mạch khuyết) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Với mọi thứ tự toàn phần trên $E$,
$$ \chi(M, t) = \sum_{k=0}^{r} (-1)^k N_k \, t^{r-k} . $$ {#eq:glt-broken}
Vậy $\lvert w_k \rvert = N_k$ với $0 \le k \le r$ nếu $M$ không có phần tử khuyên.
:::

::: proof
Kế hoạch: bắt đầu từ tổng theo mọi tập con trong @eq:glt-subsets, và triệt tiêu theo từng cặp các hạng tử của các tập chứa một mạch khuyết.

Với $A \subseteq E$, cho $D(A)$ là tập gồm các phần tử $e \in E$ có $e \in \operatorname{cl}(A_{>e})$.

Bước 1: $D(A) \neq \emptyset$ khi và chỉ khi $A$ chứa một mạch khuyết. Cho $C$ là một mạch có phần tử nhỏ nhất $c$, và cho $C \setminus \{c\} \subseteq A$. Khi đó $C \setminus \{c\} \subseteq A_{>c}$. Phần tử $c$ không thuộc $A_{>c}$, và $C \subseteq A_{>c} \cup \{c\}$. Vậy $c \in \operatorname{cl}(A_{>c})$ theo mô tả bao đóng bằng các mạch trong @sec:mtd-closure, và $c \in D(A)$. Ngược lại, cho $e \in D(A)$. Vì $e \notin A_{>e}$, cũng mô tả đó cho một mạch $C$ với $e \in C \subseteq A_{>e} \cup \{e\}$. Các phần tử khác của $C$ đều lớn hơn $e$. Vậy $e$ là phần tử nhỏ nhất của $C$, và $C \setminus \{e\} \subseteq A$ là một mạch khuyết.

Bước 2: nếu $X \subseteq E$ và $e \in \operatorname{cl}(X)$, thì $\operatorname{cl}(X \cup \{e\}) = \operatorname{cl}(X)$. Thật vậy, $X \cup \{e\} \subseteq \operatorname{cl}(X)$, nên $\operatorname{cl}(X \cup \{e\}) \subseteq \operatorname{cl}(\operatorname{cl}(X)) = \operatorname{cl}(X)$. Bao hàm thức còn lại đúng vì bao đóng là đơn điệu (@thm:mtd-closure).

Bước 3: cho $D(A) \neq \emptyset$, cho $e$ là phần tử nhỏ nhất của $D(A)$, và cho $A' = A \mathbin{\triangle} \{e\}$. Khi đó $\operatorname{cl}(A') = \operatorname{cl}(A)$ và $D(A') = D(A)$. Với khẳng định thứ nhất, đặt $X = A \setminus \{e\}$. Khi đó $A_{>e} \subseteq X$, nên $e \in \operatorname{cl}(X)$, và Bước 2 cho $\operatorname{cl}(X \cup \{e\}) = \operatorname{cl}(X)$. Hai tập $A$ và $A'$ là $X$ và $X \cup \{e\}$ theo một thứ tự nào đó, nên chúng có cùng bao đóng. Với khẳng định thứ hai, cho $f \in E$.

- Nếu $f \ge e$, thì $A'_{>f} = A_{>f}$, vì hai tập này chỉ có thể khác nhau ở $e$. Vậy $f \in D(A')$ khi và chỉ khi $f \in D(A)$.
- Nếu $f < e$, đặt $X_f = A_{>f} \setminus \{e\}$. Khi đó $A_{>e} \subseteq X_f$, nên $e \in \operatorname{cl}(X_f)$. Theo Bước 2, hai tập $X_f$ và $X_f \cup \{e\}$ có cùng bao đóng. Hai tập này là $A_{>f}$ và $A'_{>f}$ theo một thứ tự nào đó, nên một lần nữa $f \in D(A')$ khi và chỉ khi $f \in D(A)$.

Bước 4: phép ghép cặp. Cho $\mathcal{B}$ là họ gồm các tập chứa một mạch khuyết, và với $A \in \mathcal{B}$, cho $\varphi(A) = A \mathbin{\triangle} \{\min D(A)\}$. Theo Bước 1 và Bước 3, $\varphi(A) \in \mathcal{B}$ và $\min D(\varphi(A)) = \min D(A)$, nên $\varphi(\varphi(A)) = A$. Ngoài ra $\varphi(A) \neq A$. Vậy $\varphi$ chia $\mathcal{B}$ thành các cặp. Hai tập của một cặp có cùng bao đóng, và do đó có cùng hạng, vì $r(\operatorname{cl}(A)) = r(A)$. Số phần tử của chúng chênh nhau $1$. Vậy các hạng tử của chúng trong @eq:glt-subsets triệt tiêu nhau, và
$$ \chi(M, t) = \sum_{A \text{ NBC}} (-1)^{\lvert A \rvert} \, t^{r - r(A)} . $$
Mỗi tập NBC $A$ đều độc lập, nên $r(A) = \lvert A \rvert$. Nhóm các tập theo số phần tử, ta được @eq:glt-broken. Nếu $M$ không có phần tử khuyên, so sánh với @eq:glt-characteristic: $w_k = (-1)^k N_k$.
:::

Chứng minh này không cần xét riêng trường hợp có phần tử khuyên. Nếu $M$ có một phần tử khuyên, thì mọi tập đều nằm trong $\mathcal{B}$, mọi hạng tử đều triệt tiêu, và cả hai vế của @eq:glt-broken đều bằng $0$.

Các tập NBC thay đổi theo thứ tự, nhưng theo định lý, số lượng của chúng không thay đổi. Với thứ tự ngược $34 < 24 < 23 < 14 < 13 < 12$ trên $K_4$, các tam giác cho các mạch khuyết $\{12, 13\}$, $\{12, 14\}$, $\{13, 14\}$ và $\{23, 24\}$. Bây giờ tập $\{12, 13\}$ không phải là tập NBC, nhưng các số đếm vẫn là $1, 6, 11, 6$.

Hàm `NBC` của `examples/D13/flats` đếm các tập NBC theo từng số phần tử. Hàm này bỏ bit thấp nhất của mỗi mạch rồi kiểm tra mọi tập con.

```go file=examples/D13/flats/flats.go region=nbc
bc := BrokenCircuits(m)
out := make([]int64, m.N+1)
for a := range Set(1 << m.N) {
    if !HasBroken(a, bc) {
        out[a.Len()]++
    }
}
return out
```

Các phép thử kiểm tra @eq:glt-broken và phép ghép cặp $\varphi$ của chứng minh với mọi thứ tự các phần tử của mọi matroid không có phần tử khuyên trên nhiều nhất năm phần tử, và với một thứ tự cố định trên các matroid lớn hơn.

## Các giá trị Möbius

Phép ghép cặp $\varphi$ giữ nguyên bao đóng. Vậy nó cũng triệt tiêu các hạng tử theo từng phẳng, và điều này cho một cách đếm cho mỗi giá trị Möbius.

::: corollary cor:glt-nbc-mobius (Các giá trị Möbius qua các tập NBC) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $M$ không có phần tử khuyên, và cho $F$ là một phẳng của $M$. Khi đó $(-1)^{r(F)} \mu(F)$ là số tập NBC $A$ có $\operatorname{cl}(A) = F$. Mỗi tập như vậy có $r(F)$ phần tử, và có ít nhất một tập như vậy.
:::

::: proof
Sau chứng minh của @prop:glt-subsets, ta đã thấy rằng $\mu(F) = \sum_{\operatorname{cl}(A) = F} (-1)^{\lvert A \rvert}$. Trong tổng này, các tập chứa một mạch khuyết triệt tiêu theo từng cặp, theo Bước 4 ở trên. Một tập NBC $A$ có $\operatorname{cl}(A) = F$ thì độc lập và có $r(A) = r(F)$, nên $\lvert A \rvert = r(F)$, và hạng tử của nó là $(-1)^{r(F)}$. Điều này chứng minh cách đếm.

Bây giờ ta dựng một tập như vậy. Duyệt các phần tử của $F$ theo thứ tự tăng dần, và đưa một phần tử vào $A$ khi nó không nằm trong bao đóng của các phần tử đã có trong $A$. Một phần tử được thêm vào làm tăng hạng thêm $1$, nên $A$ độc lập. Mỗi phần tử của $F$ nằm trong $A$ hoặc nằm trong bao đóng của một phần của $A$, nên $F \subseteq \operatorname{cl}(A) \subseteq \operatorname{cl}(F) = F$.

Giả sử $A$ chứa một mạch khuyết $C \setminus \{c\}$, trong đó $c$ là phần tử nhỏ nhất của $C$. Khi đó $c \notin A$, vì $A$ độc lập. Ngoài ra $c \in \operatorname{cl}(C \setminus \{c\}) \subseteq F$. Vậy khi quá trình gặp $c$, phần tử $c$ nằm trong bao đóng của tập $S$ gồm các phần tử đã được thêm vào trước đó, và tất cả các phần tử này đều nhỏ hơn $c$. Do đó có một mạch $C'$ với $c \in C' \subseteq S \cup \{c\}$. Vì $c$ không phải là phần tử khuyên, $C'$ có một phần tử nhỏ hơn $c$, và do đó $C' \neq C$. Theo luật loại trừ (C3) của @thm:mtd-circuits, có một mạch nằm trong $(C \cup C') \setminus \{c\} \subseteq A$. Điều này không thể xảy ra, vì $A$ độc lập.
:::

Vậy hệ quả này chứng minh lại rằng $(-1)^{r(F)} \mu(F) > 0$ với mọi phẳng $F$, tức là phần 3 của @thm:mfl-sign cho các dàn hình học. Ở đây số dương đó là một số đếm. Trong @ex:glt-k4-broken, phẳng $E$ có sáu tập NBC có ba cạnh, và $\mu(E) = -6$, tức là giá trị $(-1)^{3} \, 3!$ của $\Pi_4$ trong @thm:mob-partition-lattice. Tam giác $\{12, 13, 23\}$ có hai tập NBC là $\{12, 13\}$ và $\{12, 23\}$, nên giá trị Möbius của nó là $2$. Phẳng $\{12, 34\}$ có một tập NBC là $\{12, 34\}$, và giá trị của nó là $1$.

::: check chk:glt-broken-circuits

1. Sắp thứ tự các cạnh của một tam giác là $a < b < c$. Tìm các mạch khuyết của nó và các số $N_k$, rồi so sánh chúng với $\chi$ của tam giác.
2. Trong @ex:glt-k4-broken, tìm các tập NBC có bao đóng là tam giác $\{23, 24, 34\}$.
3. Vì sao không tập NBC nào có nhiều hơn $r$ phần tử?
:::
