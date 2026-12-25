---
title: Đơn tử và đối đơn tử
source: content/F6-category-theory/08-monads/02-mnd-definition.md
source_hash: "4700e9b2"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa đơn tử trên một phạm trù bất kỳ và khái niệm đối ngẫu của nó, đối đơn tử. Trên một tập sắp thứ tự bộ phận, một đơn tử là một toán tử bao đóng. Mỗi phép liên hợp cho một đơn tử, và phép liên hợp của vị nhóm tự do cho đơn tử danh sách.

## Định nghĩa

::: definition def:mnd-monad (Đơn tử)
Cho $\mathcal{C}$ là một phạm trù. Một **đơn tử** trên $\mathcal{C}$ là một bộ ba $(T, \eta, \mu)$ gồm một hàm tử $T \colon \mathcal{C} \to \mathcal{C}$ và hai phép biến đổi tự nhiên $\eta \colon 1_{\mathcal{C}} \Rightarrow T$ và $\mu \colon T \circ T \Rightarrow T$, sao cho với mỗi vật $X$
$$ \mu_X \circ T(\mu_X) = \mu_X \circ \mu_{T(X)} , \qquad \mu_X \circ \eta_{T(X)} = 1_{T(X)} = \mu_X \circ T(\eta_X) . $$
Phép biến đổi $\eta$ là đơn vị và $\mu$ là phép nhân. Phương trình thứ nhất là luật kết hợp và hai phương trình còn lại là các luật đơn vị.
:::

::: lean def:mnd-monad
:::

Một đơn tử là một [[functor]] $T$ cùng với hai [[natural-transformation|phép biến đổi tự nhiên]], và các luật so sánh các cấu xạ đi ra từ $T(T(T(X)))$ và $T(X)$. @fig:mnd-laws lần theo các luật cho danh sách.

::: figure fig:mnd-laws {fig=f6-mnd-laws width=0.95}
Các luật đơn vị và luật kết hợp của một đơn tử, lần theo cho đơn tử danh sách trên $X = \{a, b\}$. Bên trái: các luật đơn vị $\mu \circ \eta_T = 1 = \mu \circ T(\eta)$, trên danh sách $[a, b]$. Đơn vị $\eta_T$ bọc cả danh sách, $T(\eta)$ bọc từng chữ cái, và $\mu$ làm phẳng cả hai trở lại thành $[a, b]$. Bên phải: luật kết hợp $\mu \circ T(\mu) = \mu \circ \mu_T$, trên một danh sách các danh sách các danh sách. Ánh xạ $T(\mu)$ làm phẳng từng phần tử, $\mu_T$ làm phẳng tầng ngoài, và cả hai đường đều cho $[a, b, a, b]$. Chương trình kiểm tra các luật đơn vị trên $15$ danh sách có độ dài không quá $3$, và luật kết hợp trên $3307$ danh sách các danh sách các danh sách có không quá $2$ phần tử ở mỗi tầng.
:::

Sau đây là ba ví dụ.

1. Các đơn tử danh sách, maybe, tập lũy thừa và tác động của @sec:mnd-examples là các đơn tử trên $\mathsf{Set}$.
2. Hàm tử đồng nhất với $\eta = 1$ và $\mu = 1$ là đơn tử đồng nhất trên một phạm trù bất kỳ.
3. Cho $M$ là một [[monoid]] với phần tử đơn vị $e$. Khi đó $T(X) = M \times X$ với $\eta_X(x) = (e, x)$ và $\mu_X(m, (n, x)) = (mn, x)$ là một đơn tử trên $\mathsf{Set}$. Các luật của đơn tử là các luật của $M$. Với một nhóm $M = G$, đây là đơn tử tác động.

Gói `monad` lưu một đơn tử trên các tập hữu hạn bằng các bảng. Một tập có $n$ phần tử là $\{0, \dots, n - 1\}$, và gói lưu kích thước của $T(X)$, các bảng của $\eta_X$ và $\mu_X$, và bảng của $T(f)$ với mỗi ánh xạ $f$. @alg:mnd-laws kiểm tra ba luật.

::: algorithm alg:mnd-laws (Các luật của đơn tử trên một tập hữu hạn)
1. đặt $t = |T(X)|$, và tính các bảng $\eta_X$, $\mu_X$, $\eta_{T(X)}$, $T(\eta_X)$, $\mu_{T(X)}$ và $T(\mu_X)$
2. nếu $\mu_X \circ \eta_{T(X)} \ne 1$ trên $t$ phần tử của $T(X)$, dừng: luật đơn vị trái không đúng
3. nếu $\mu_X \circ T(\eta_X) \ne 1$, dừng: luật đơn vị phải không đúng
4. nếu $\mu_X \circ T(\mu_X) \ne \mu_X \circ \mu_{T(X)}$ trên $T(T(T(X)))$, dừng: luật kết hợp không đúng
5. trả về đúng
:::

::: lean alg:mnd-laws
:::

Các bước 2 và 3 tốn $O(t)$ bước, và bước 4 tốn $O(|T(T(T(X)))|)$ bước. Với đơn tử tập lũy thừa trên $2$ điểm, $t = 4$ và $|T(T(T(X)))| = 2^{16}$. Hàm `CheckLaws` cũng kiểm tra tính tự nhiên trên mọi ánh xạ giữa các tập nhỏ. Sau đây là ba luật.

```go file=examples/F6/monad/monad.go region=laws
t := T.Size(n)
mu, eta := T.Mult(n), T.Unit(n)
if !equal(then(T.Unit(t), mu), identity(t)) { // μ ∘ η_T = 1
    return fmt.Errorf("monad: the left unit law fails on %d points", n)
}
if !equal(then(T.Map(eta, t), mu), identity(t)) { // μ ∘ T(η) = 1
    return fmt.Errorf("monad: the right unit law fails on %d points", n)
}
left := then(T.Map(mu, t), mu) // μ ∘ T(μ) on T(T(T(X)))
right := then(T.Mult(t), mu)   // μ ∘ μ_T on T(T(T(X)))
if !equal(left, right) {
    return fmt.Errorf("monad: the associative law fails on %d points", n)
}
```

## Đối đơn tử

Hãy đảo chiều các mũi tên. Một **đối đơn tử** trên $\mathcal{C}$ là một bộ ba $(T, \varepsilon, \delta)$ gồm một hàm tử $T \colon \mathcal{C} \to \mathcal{C}$ và các phép biến đổi tự nhiên $\varepsilon \colon T \Rightarrow 1_{\mathcal{C}}$ và $\delta \colon T \Rightarrow T \circ T$ với
$$ T(\delta_X) \circ \delta_X = \delta_{T(X)} \circ \delta_X , \qquad \varepsilon_{T(X)} \circ \delta_X = 1_{T(X)} = T(\varepsilon_X) \circ \delta_X . $$
Một đối đơn tử trên $\mathcal{C}$ là một đơn tử trên phạm trù đối $\mathcal{C}^{\mathrm{op}}$. Sau đây là ba ví dụ.

1. Phần trong của một tôpô trên $X$ là một đối đơn tử trên tập sắp thứ tự bộ phận các tập con của $X$, vì $\mathrm{int}(A) \subseteq A$ và $\mathrm{int}(A) \subseteq \mathrm{int}(\mathrm{int}(A))$.
2. Trên $\mathsf{Top}$, cho $T(X)$ là tập $X$ với tôpô rời rạc. Ánh xạ đồng nhất $T(X) \to X$ liên tục, và nó là $\varepsilon_X$. Ánh xạ $\delta_X$ là ánh xạ đồng nhất của $T(X)$.
3. Trên $\mathsf{Set}$, cố định một tập $A$. Khi đó $T(X) = X \times A$ với $\varepsilon_X(x, a) = x$ và $\delta_X(x, a) = ((x, a), a)$ là một đối đơn tử. Một ánh xạ $T(X) \to Y$ là một ánh xạ $X \to Y$ có thể đọc một giá trị từ $A$.

## Đơn tử trên một tập sắp thứ tự bộ phận

Một tập sắp thứ tự bộ phận $P$ là một phạm trù có một cấu xạ $x \to y$ khi $x \le y$ (@def:cat-preorder). Nhắc lại rằng một toán tử bao đóng trên $P$ là một ánh xạ đơn điệu $c$ với $x \le c(x)$ và $c(c(x)) = c(x)$.

::: proposition prop:mnd-closure-operator (Đơn tử trên một tập sắp thứ tự bộ phận là toán tử bao đóng)
Cho $P$ là một tập sắp thứ tự bộ phận. Một đơn tử trên $P$ chính là một ánh xạ đơn điệu $c \colon P \to P$ với $x \le c(x)$ và $c(c(x)) \le c(x)$ với mỗi $x$. Một ánh xạ như vậy thỏa mãn $c(c(x)) = c(x)$, nên nó là một toán tử bao đóng.
:::

::: proof
Một hàm tử $c \colon P \to P$ là một ánh xạ trên các vật gửi $x \le y$ thành $c(x) \le c(y)$, vì mỗi tập hom có nhiều nhất một phần tử. Một phép biến đổi tự nhiên $1 \Rightarrow c$ là một họ các cấu xạ $x \to c(x)$, nên nó tồn tại đúng khi $x \le c(x)$ với mọi $x$, và khi đó nó duy nhất. Các hình vuông tự nhiên giao hoán, vì hai cấu xạ có cùng các đầu mút thì bằng nhau. Tương tự, một phép biến đổi tự nhiên $c \circ c \Rightarrow c$ tồn tại đúng khi $c(c(x)) \le c(x)$ với mọi $x$. Ba luật là các phương trình giữa các cấu xạ có cùng các đầu mút, nên chúng đúng. Cuối cùng, $c(x) \le c(c(x))$ theo $x \le c(x)$ tại phần tử $c(x)$, nên $c(c(x)) = c(x)$.
:::

::: lean prop:mnd-closure-operator
:::

Sau đây là ba ví dụ.

1. Cho $X$ là một không gian tôpô. Phép lấy bao đóng $A \mapsto \overline{A}$ trên tập sắp thứ tự bộ phận $(\mathcal{P}(X), \subseteq)$ thỏa mãn $A \subseteq \overline{A}$ và $\overline{\overline{A}} = \overline{A}$. Nó bảo toàn các hợp hữu hạn, nên nó đơn điệu (@thm:tsp-closure-axioms). Vậy mỗi [[kuratowski-closure-operator|toán tử bao đóng]] của Kuratowski là một đơn tử trên $\mathcal{P}(X)$. @fig:mnd-closure cho một ví dụ trên $3$ điểm.
2. Cho $G$ là một nhóm. Ánh xạ gửi một tập con $A$ đến nhóm con $\langle A \rangle$ do nó sinh ra là một đơn tử trên $(\mathcal{P}(G), \subseteq)$. Nó là toán tử bao đóng của [[galois-connection|liên thông Galois]] giữa các tập con và các nhóm con (@prop:adj-galois-closure).
3. Trên tập sắp thứ tự bộ phận $(\mathbb{R}, \le)$, ánh xạ phần nguyên trên $x \mapsto \lceil x \rceil$ là một đơn tử, vì $x \le \lceil x \rceil$ và $\lceil \lceil x \rceil \rceil = \lceil x \rceil$.

::: figure fig:mnd-closure {fig=f6-mnd-closure width=0.85}
Bao đóng của một tôpô trên $3$ điểm, như một đơn tử trên tập sắp thứ tự bộ phận gồm $8$ tập con. Không gian $X = \{a, b, c\}$ có các tập mở $\varnothing$, $\{a\}$, $\{b\}$, $\{a, b\}$ và $X$, nên các tập đóng của nó là $X$, $\{b, c\}$, $\{a, c\}$, $\{c\}$ và $\varnothing$. Tập sắp thứ tự bộ phận các tập con được vẽ bằng biểu đồ Hasse của nó, với các tập đóng có màu, và một mũi tên nét đứt đi từ mỗi tập trong $3$ tập không đóng đến bao đóng của nó. Đơn vị là $A \subseteq \mathrm{cl}(A)$ và phép nhân là $\mathrm{cl}(\mathrm{cl}(A)) \subseteq \mathrm{cl}(A)$. Chương trình kiểm tra rằng $\mathrm{cl}$ đơn điệu với hai tính chất này, và rằng các đại số, tức các tập $A$ với $\mathrm{cl}(A) \subseteq A$, là $5$ tập đóng.
:::

## Đơn tử từ phép liên hợp

Cho $F \dashv G$ là một [[adjunction]] với $F \colon \mathcal{C} \to \mathcal{D}$ và $G \colon \mathcal{D} \to \mathcal{C}$. [[adjunction-unit|Đơn vị]] của nó là $\eta \colon 1 \Rightarrow G F$ và [[adjunction-counit|đối đơn vị]] của nó là $\varepsilon \colon F G \Rightarrow 1$. Chúng thỏa mãn [[triangle-identities|các đẳng thức tam giác]] $\varepsilon_{F(X)} \circ F(\eta_X) = 1$ và $G(\varepsilon_Y) \circ \eta_{G(Y)} = 1$ (@thm:adj-unit-counit).

::: theorem thm:mnd-from-adjunction (Đơn tử của một phép liên hợp)
Cho $F \dashv G$ là một phép liên hợp với đơn vị $\eta$ và đối đơn vị $\varepsilon$, trong đó $F \colon \mathcal{C} \to \mathcal{D}$. Khi đó $T = G F$ với đơn vị $\eta$ và phép nhân $\mu_X = G(\varepsilon_{F(X)})$ là một đơn tử trên $\mathcal{C}$. Một cách đối ngẫu, $F G$ với đối đơn vị $\varepsilon$ và $\delta_Y = F(\eta_{G(Y)})$ là một đối đơn tử trên $\mathcal{D}$.
:::

::: proof
Họ $\mu_X = G(\varepsilon_{F(X)})$ tự nhiên theo $X$. Với $f \colon X \to X'$, tính tự nhiên của $\varepsilon$ tại cấu xạ $F(f)$ cho $\varepsilon_{F(X')} \circ F G F(f) = F(f) \circ \varepsilon_{F(X)}$. Áp dụng $G$ ta được $\mu_{X'} \circ T(T(f)) = T(f) \circ \mu_X$.

Luật đơn vị trái là đẳng thức tam giác thứ hai tại $Y = F(X)$:
$$ \mu_X \circ \eta_{T(X)} = G(\varepsilon_{F(X)}) \circ \eta_{G(F(X))} = 1_{G(F(X))} . $$
Luật đơn vị phải là $G$ áp dụng vào đẳng thức tam giác thứ nhất:
$$ \mu_X \circ T(\eta_X) = G(\varepsilon_{F(X)}) \circ G(F(\eta_X)) = G(\varepsilon_{F(X)} \circ F(\eta_X)) = 1 . $$
Với luật kết hợp, áp dụng tính tự nhiên của $\varepsilon$ vào cấu xạ $\varepsilon_{F(X)} \colon F G F(X) \to F(X)$. Điều này cho $\varepsilon_{F(X)} \circ F G(\varepsilon_{F(X)}) = \varepsilon_{F(X)} \circ \varepsilon_{F G F(X)}$. Áp dụng $G$ ta được
$$ \mu_X \circ T(\mu_X) = G(\varepsilon_{F(X)}) \circ G(\varepsilon_{F G F(X)}) = \mu_X \circ \mu_{T(X)} . $$
Phần đối đơn tử có cùng chứng minh với vai trò của $\eta$ và $\varepsilon$ đổi cho nhau, và @exr:mnd-from-adjunction viết nó ra đầy đủ.
:::

::: lean thm:mnd-from-adjunction
:::

Sau đây là ba ví dụ.

1. *Danh sách.* Cho $F \colon \mathsf{Set} \to \mathsf{Mon}$ gửi $S$ đến vị nhóm tự do $S^\ast$, và cho $G$ là hàm tử quên. Khi đó $G F(S) = S^\ast$, và $\eta_S(s) = [s]$. Đối đơn vị $\varepsilon_M$ nhân hết một danh sách các phần tử của một vị nhóm $M$. Tại $M = S^\ast$, nó ghép nối một danh sách các danh sách, nên $\mu_S$ làm phẳng. Đây là đơn tử danh sách.
2. *Maybe.* Cho $F$ gửi một tập $X$ đến tập có điểm gốc $(X + 1, \ast)$, và cho $G$ quên điểm gốc. Một ánh xạ giữa các tập có điểm gốc $X + 1 \to Y$ là một ánh xạ $X \to Y$, vì $\ast$ phải đi đến điểm gốc. Đối đơn vị $\varepsilon_{(Y, y_0)} \colon G(Y) + 1 \to Y$ là ánh xạ đồng nhất trên $Y$ và gửi $\ast$ đến $y_0$. Tại $F(X)$, nó gộp hai điểm mới lại. Đây là đơn tử maybe.
3. *Không gian rời rạc.* Với $D \dashv U$ (@prop:adj-discrete-indiscrete), $U D(S) = S$ và cả $\eta$ lẫn $\mu$ đều là các ánh xạ đồng nhất. Đơn tử trên $\mathsf{Set}$ là đơn tử đồng nhất. Đối đơn tử $D U$ trên $\mathsf{Top}$ là đối đơn tử thứ hai ở trên.

Hai đơn tử của @sec:mnd-examples cũng đến từ các phép liên hợp. Đơn tử tác động đến từ $G$-tập tự do $G \times X$ và hàm tử quên. Đơn tử tập lũy thừa đến từ nửa dàn trên đầy đủ tự do, như @sec:mnd-algebras chỉ ra. Một liên thông Galois $f \dashv g$ giữa các tập sắp thứ tự bộ phận cho toán tử bao đóng $g \circ f$, chính là đơn tử của phép liên hợp đó.

::: check chk:mnd-definition
1. Đơn tử $G F$ của phép liên hợp $- \times Y \dashv (-)^Y$ trên $\mathsf{Set}$ là gì? Hãy viết $\eta_X$.
2. Trên tập sắp thứ tự bộ phận $\{0 < 1 < 2\}$, ánh xạ $c$ với $c(0) = 1$, $c(1) = 1$ và $c(2) = 2$ có phải là một đơn tử không? Còn ánh xạ với $c(0) = 2$, $c(1) = 1$ và $c(2) = 2$ thì sao?
3. Với phép liên hợp của nhóm tự do, hãy mô tả $\mu_S$ trên một từ gồm các từ.
:::
