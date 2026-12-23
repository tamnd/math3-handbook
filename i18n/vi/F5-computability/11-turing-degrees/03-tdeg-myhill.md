---
title: "Định lý đẳng cấu Myhill"
source: content/F5-computability/11-turing-degrees/03-tdeg-myhill.md
source_hash: "65d0cad9"
translator: agent
reviewed_by: ""
---

Hai tập tương đương $1$ chỉ khác nhau ở một cách đặt lại tên các số, và cách đặt lại tên đó là tính được. Chứng minh là phương pháp qua lại của F2 (@thm:dfn-cantor), với các phép quy dẫn thay cho thứ tự.

Một *đẳng cấu tính được* từ $A$ tới $B$ là một song ánh tính được $h \colon \mathbb{N} \to \mathbb{N}$ với $x \in A \iff h(x) \in B$ với mọi $x$. Nghịch đảo của nó cũng tính được: để tìm $h^{-1}(y)$, hãy tìm $x$ với $h(x) = y$.

::: theorem thm:tdeg-myhill-isomorphism (Định lý đẳng cấu Myhill) {lean="none: chứng minh dựng phép đẳng cấu bằng một cách dựng qua lại, và chứng minh này dài"}
Nếu $A \le_1 B$ và $B \le_1 A$, thì có một đẳng cấu tính được từ $A$ tới $B$.
:::

::: proof
Cho $f$ là một phép quy dẫn một-một từ $A$ về $B$, và $g$ là một phép như vậy từ $B$ về $A$. Ta dựng các ánh xạ đơn ánh hữu hạn $h_0 \subseteq h_1 \subseteq \cdots$ với $x \in A \iff h_k(x) \in B$ với mỗi $x$ trong miền xác định. Đặt $h_0 = \emptyset$.

*Đi tới.* Ở bước $2n + 1$, cho $x$ là số nhỏ nhất nằm ngoài miền xác định của $h = h_{2n}$. Đặt $x_0 = x$ và $y_0 = f(x_0)$. Chừng nào $y_j$ còn nằm trong tập giá trị của $h$, đặt $x_{j + 1} = h^{-1}(y_j)$ và $y_{j + 1} = f(x_{j + 1})$. Với mỗi $j$, $x \in A \iff y_j \in B$: điều này đúng với $j = 0$ vì $f$ là một phép quy dẫn, và $y_j \in B \iff x_{j + 1} \in A \iff y_{j + 1} \in B$ theo tính chất của $h$ và của $f$. Các số $x_0, x_1, \dots$ đôi một khác nhau. Nếu không, lấy $j$ nhỏ nhất với $x_j = x_i$ cho một $i < j$ nào đó. Khi đó $i \ge 1$, vì $x_0$ nằm ngoài miền xác định còn $x_j$ nằm trong nó. Vậy $y_{i - 1} = h(x_i) = h(x_j) = y_{j - 1}$, và $x_{i - 1} = x_{j - 1}$ vì $f$ là đơn ánh, trái với cách chọn $j$. Miền xác định của $h$ hữu hạn, nên có một $y_m$ nằm ngoài tập giá trị. Đặt $h_{2n + 1} = h \cup \{ (x, y_m) \}$.

*Đi lui.* Ở bước $2n + 2$, làm tương tự với $B$, $A$, $g$ và $h^{-1}$ cho số nhỏ nhất nằm ngoài tập giá trị của $h_{2n + 1}$.

Cho $h$ là hợp của các $h_k$. Như trong @thm:dfn-cantor, bước $2n + 1$ đưa $0, \dots, n$ vào miền xác định và bước $2n + 2$ đưa $0, \dots, n$ vào tập giá trị. Vậy $h$ là một song ánh với $x \in A \iff h(x) \in B$. Nó tính được: để tìm $h(x)$, hãy chạy các bước cho tới bước $2x + 1$.
:::

Bước đi tới đi theo một chuỗi. Trong Go nó như sau, với `inv` là nghịch đảo của $h$:

```go file=examples/F5/priority/simple.go region=forth
y := f(x)
chain := []int{y}
for {
    x1, used := inv[y]
    if !used {
        break
    }
    y = f(x1) // h(x1) was the old y; now y = f(x1), and x1 ∈ A ⟺ y ∈ B ⟺ x ∈ A
    chain = append(chain, y)
}
```

Cho $A$ là tập các số chẵn và $B$ là tập các bội của $3$. Các ánh xạ `F`, $f(x) = x + \lfloor x / 2 \rfloor$, và `G`, $g(y) = 2y$ nếu $3 \mid y$ và $g(y) = 2y + 1$ trong trường hợp ngược lại, là các phép quy dẫn một-một. @fig:tdeg-back-and-forth cho thấy $10$ bước đầu của `BackForth`. Ở bước $3$ giá trị $f(1) = 1$ đã bị chiếm, vì bước $2$ đã ghép $h(3) = 1$. Vậy chuỗi đi tiếp tới $f(3) = 4$, và $h(1) = 4$.

::: figure fig:tdeg-back-and-forth {fig=f5-tdeg-back-and-forth width=1.0}
$10$ bước đầu của `BackForth` cho các số chẵn (ở trên, tô đậm) và các bội của $3$ (ở dưới, tô đậm). Các đường liền là các bước đi tới, các đường nét đứt là các bước đi lui, và mỗi đường mang số thứ tự bước của nó. Bước $3$ đi theo chuỗi $f(1) = 1 = h(3)$, $f(3) = 4$.
:::

::: proposition prop:tdeg-creative-iso (Mọi tập sáng tạo đều là bản sao của $K$) {lean="none: chứng minh cần các định lý của Myhill, mà thư viện này chưa phát biểu"}
Mọi tập sáng tạo đều đẳng cấu tính được với $K$. Nói riêng, điều này đúng với $K_0$ và với $\mathrm{Thm}_T$ của @prop:tdeg-theory-creative.
:::

::: proof
Cho $C$ là tập sáng tạo. Khi đó $K \le_1 C$ theo @thm:tdeg-myhill-creative, và $C \le_1 K$, vì $C$ là c.e. (@exr:rice-k-complete). Áp dụng @thm:tdeg-myhill-isomorphism.
:::

::: check chk:tdeg-myhill
1. Hãy tìm một đẳng cấu tính được từ tập các số chẵn tới tập các số lẻ.
2. Vì sao bước đi tới cần $f$ là đơn ánh?
3. $\{ 0 \}$ và $\{ 0, 1 \}$ có đẳng cấu tính được không?
:::
