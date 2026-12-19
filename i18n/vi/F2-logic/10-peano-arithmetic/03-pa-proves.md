---
title: Những gì số học Peano chứng minh được
source: content/F2-logic/10-peano-arithmetic/03-pa-proves.md
source_hash: "7f2a78a6"
translator: agent
reviewed_by: ""
---

Với lược đồ quy nạp, các luật số học mà F1 đã chứng minh bằng quy nạp trở thành định lý của $\mathsf{PA}$. Ta chứng minh chúng trong một mô hình $\mathfrak{M}$ bất kỳ của $\mathsf{PA}$ rồi dùng định lý đầy đủ, như trong @sec:pa-axioms. Để áp dụng $\mathrm{I}_\varphi$, ta kiểm tra $\varphi(0)$ và bước từ $\varphi(x)$ sang $\varphi(S(x))$, với các giá trị cố định của các tham số. Ta viết $\mathsf{PA} \vdash \varphi$ cho một công thức $\varphi$ khi $\mathsf{PA}$ suy ra được bao đóng phổ dụng của nó.

## Các luật của phép cộng và phép nhân

::: proposition prop:pa-add-commutative (Các luật số học trong PA)
$\mathsf{PA}$ chứng minh các công thức sau:

1. $0 + x = x$ và $S(x) + y = S(x + y)$;
2. $x + y = y + x$ và $(x + y) + z = x + (y + z)$;
3. $x + z = y + z \to x = y$;
4. $x \cdot y = y \cdot x$, $(x \cdot y) \cdot z = x \cdot (y \cdot z)$ và $x \cdot (y + z) = x \cdot y + x \cdot z$.
:::

::: proof
Ta chứng minh phần 1 và 2. @exr:pa-arith-laws yêu cầu chứng minh phần 3 và 4.

1. Cho $\varphi(x)$ là $0 + x = x$. Khi đó $\varphi(0)$ đúng theo Q4, và nếu $0 + x = x$ thì $0 + S(x) = S(0 + x) = S(x)$ theo Q5. Vậy $\mathrm{I}_\varphi$ cho $\forall x \, \varphi(x)$. Với luật thứ hai, cố định $x$ và quy nạp theo $y$ với tham số $x$. Với $y = 0$, $S(x) + 0 = S(x) = S(x + 0)$ theo Q4. Nếu $S(x) + y = S(x + y)$, thì $S(x) + S(y) = S(S(x) + y) = S(S(x + y)) = S(x + S(y))$ theo Q5 hai lần.
2. Cố định $x$ và quy nạp theo $y$. Với $y = 0$, $x + 0 = x = 0 + x$ theo Q4 và phần 1. Nếu $x + y = y + x$, thì $x + S(y) = S(x + y) = S(y + x) = S(y) + x$ theo Q5 và phần 1. Với tính kết hợp, cố định $x$ và $y$ và quy nạp theo $z$. Với $z = 0$, cả hai vế đều bằng $x + y$. Bước quy nạp là $(x + y) + S(z) = S((x + y) + z) = S(x + (y + z)) = x + S(y + z) = x + (y + S(z))$, theo Q5 ba lần.
:::

Chứng minh tính giao hoán dùng quy nạp cho công thức $x + y = y + x$ với tham số $x$. Mô hình của @prop:pa-q-not-commutative thỏa $\mathsf{Q}$ nhưng không thỏa tiên đề quy nạp này.

## Thứ tự

::: proposition prop:pa-order (Các luật thứ tự trong PA)
$\mathsf{PA}$ chứng minh các công thức sau:

1. $\neg (x < x)$, và $(x < y \wedge y < z) \to x < z$;
2. $x < y \vee x = y \vee y < x$;
3. $x < S(y) \leftrightarrow x \leq y$;
4. $0 \leq x$;
5. $x < y \to x + z < y + z$, và $(x < y \wedge z \neq 0) \to x \cdot z < y \cdot z$.
:::

::: proof
Phần 3 đã được chứng minh từ $\mathsf{Q}$ trong @prop:pa-numerals. Phần 4 suy ra từ Q3, vì $0 + S(y) = S(y)$ theo @prop:pa-add-commutative.

Phần 1: theo Q8, $x < x$ nghĩa là $x + S(z) = x$ với một $z$ nào đó. Ta chứng minh $\forall z \, (x + S(z) \neq x)$ bằng quy nạp theo $x$. Với $x = 0$, $0 + S(z) = S(z) \neq 0$ theo Q1. Nếu $S(x) + S(z) = S(x)$, thì $S(x + S(z)) = S(x)$ theo phần 1 của @prop:pa-add-commutative, nên $x + S(z) = x$ theo Q2. Với tính bắc cầu, nếu $x + S(u) = y$ và $y + S(v) = z$, thì $z = x + (S(u) + S(v)) = x + S(S(u) + v)$, nên $x < z$.

Với phần 2, ta quy nạp theo $x$ cho công thức $\forall y \, (x < y \vee x = y \vee y < x)$. Với $x = 0$, phần 4 cho $0 = y$ hoặc $0 < y$. Giả sử khẳng định đúng với $x$, và cho $y$ bất kỳ. Nếu $y \leq x$, thì $y < S(x)$ theo phần 3. Nếu $x < y$, thì $x + S(z) = y$ với một $z$ nào đó. Nếu $z = 0$, thì $y = S(x)$. Nếu $z = S(w)$, thì $y = S(x + S(w)) = S(x) + S(w)$, nên $S(x) < y$.

Phần 5 là @exr:pa-arith-laws.
:::

Vậy trong mỗi mô hình của $\mathsf{PA}$, quan hệ $<$ là một thứ tự tuyến tính với phần tử nhỏ nhất $0$. Theo phần 3, không có phần tử nào nằm hẳn giữa $x$ và $S(x)$, nên thứ tự này là *rời rạc*.

## Nguyên lý số nhỏ nhất

Nguyên lý sắp tốt của F1 nói rằng mỗi tập khác rỗng các số tự nhiên có một phần tử nhỏ nhất. Trong $\mathsf{PA}$, nó trở thành một lược đồ, một câu cho mỗi công thức.

::: proposition prop:pa-least-number (Nguyên lý số nhỏ nhất)
Với mỗi công thức $\varphi(x, \bar{y})$ của $\mathcal{L}_A$,
$$ \mathsf{PA} \vdash \exists x \, \varphi(x, \bar{y}) \to \exists x \, \bigl( \varphi(x, \bar{y}) \wedge \forall z \, (z < x \to \neg \varphi(z, \bar{y})) \bigr) . $$
:::

::: proof
Cố định các giá trị của $\bar{y}$ trong một mô hình $\mathfrak{M}$ của $\mathsf{PA}$, và giả sử không có phần tử $x$ nào là phần tử nhỏ nhất thỏa $\varphi$. Cho $\psi(x)$ là $\forall z \, (z < x \to \neg \varphi(z))$, với các tham số $\bar{y}$. Khi đó $\psi(0)$ đúng theo phần 3 của @prop:pa-numerals. Giả sử $\psi(x)$. Nếu $z < S(x)$, thì $z < x$ hoặc $z = x$ theo phần 3 của @prop:pa-order. Trong trường hợp thứ nhất, $\neg \varphi(z)$ theo $\psi(x)$. Trong trường hợp thứ hai, nếu $\varphi(x)$ thì $x$ sẽ là một phần tử nhỏ nhất thỏa $\varphi$, nên $\neg \varphi(x)$. Vậy $\psi(S(x))$ đúng, và $\mathrm{I}_\psi$ cho $\forall x \, \psi(x)$. Giờ mỗi $x$ thỏa $x < S(x)$ và $\psi(S(x))$, nên $\neg \varphi(x)$. Do đó $\neg \exists x \, \varphi(x)$.
:::

## Phép chia có dư

::: proposition prop:pa-division (Phép chia có dư trong PA)
$\mathsf{PA} \vdash y \neq 0 \to \exists q \, \exists r \, (r < y \wedge x = y \cdot q + r)$, và cặp $q, r$ là duy nhất. Đặc biệt, $\mathsf{PA}$ chứng minh rằng mỗi $x$ là chẵn hoặc lẻ và không thể là cả hai:
$$ \mathsf{PA} \vdash \exists q \, (x = q + q \vee x = S(q + q)) . $$
:::

::: proof
Cố định $y \neq 0$ và quy nạp theo $x$. Với $x = 0$, lấy $q = 0$ và $r = 0$: khi đó $0 < y$ theo phần 4 của @prop:pa-order, và $y \cdot 0 + 0 = 0$. Giả sử $x = y \cdot q + r$ với $r < y$. Khi đó $S(x) = y \cdot q + S(r)$ theo Q5. Từ $r < y$ ta có $S(r) \leq y$: nếu không, $y < S(r)$ theo phần 2 của @prop:pa-order, nên $y \leq r$ theo phần 3, mâu thuẫn với $r < y$ và phần 1. Nếu $S(r) < y$, cặp $q, S(r)$ thỏa yêu cầu. Nếu $S(r) = y$, thì $S(x) = y \cdot q + y = y \cdot S(q) + 0$ theo Q7 và Q4, và cặp $S(q), 0$ thỏa yêu cầu.

Về tính duy nhất, cho $y \cdot q + r = y \cdot q' + r'$ với $r, r' < y$, và giả sử $q < q'$, nên $q' = q + S(k)$ với một $k$ nào đó. Khi đó $y \cdot q' + r' = y \cdot q + y \cdot S(k) + r'$, và $y \cdot S(k) \geq y > r$. Cùng với phần 5 của @prop:pa-order, điều này cho $y \cdot q' + r' > y \cdot q + r$, một mâu thuẫn. Vậy $q = q'$, và khi đó $r = r'$ theo phần 3 của @prop:pa-add-commutative. Khẳng định cuối là trường hợp $y = \bar{2}$, vì $\bar{2} \cdot q = q + q$.
:::

## Lượng từ bị chặn

Một số công thức có thể kiểm tra bằng một phép tìm kiếm hữu hạn. Nếu $x$ không xuất hiện trong hạng thức $t$, ta viết
$$ \forall x < t \; \varphi \quad \text{thay cho} \quad \forall x \, (x < t \to \varphi), \qquad \exists x < t \; \varphi \quad \text{thay cho} \quad \exists x \, (x < t \wedge \varphi) . $$
Đây là các *lượng từ bị chặn*.

::: definition def:pa-delta-zero (Công thức bị chặn)
Các **công thức bị chặn**, hay các công thức $\Delta_0$, của $\mathcal{L}_A$ tạo thành tập công thức nhỏ nhất chứa các công thức nguyên tử và đóng với các phép nối và với các lượng từ bị chặn $\forall x < t$ và $\exists x < t$.
:::

::: lean def:pa-delta-zero
:::

Công thức $\exists z < S(y) \; (x \cdot z = y)$ nói rằng $x$ chia hết $y$. Công thức
$$ \bar{1} < x \wedge \forall y < x \; \forall z < x \; \neg (y \cdot z = x) $$
nói rằng $x$ là số nguyên tố. Công thức $\exists y \, (y + y = x)$ không bị chặn, nhưng trong $\mathfrak{N}$ nó tương đương với công thức bị chặn $\exists y < S(x) \; (y + y = x)$.

::: proposition prop:pa-delta-zero-absolute (Q quyết định các công thức bị chặn)
Cho $\varphi(x_1, \dots, x_k)$ là một công thức bị chặn và $n_1, \dots, n_k \in \mathbb{N}$. Nếu $\mathfrak{N} \models \varphi[n_1, \dots, n_k]$, thì $\mathsf{Q} \vdash \varphi(\bar{n}_1, \dots, \bar{n}_k)$. Ngược lại, $\mathsf{Q} \vdash \neg \varphi(\bar{n}_1, \dots, \bar{n}_k)$.
:::

::: proof
Cho $\mathfrak{M} \models \mathsf{Q}$. Ta chứng minh bằng quy nạp theo $\varphi$ rằng $\mathfrak{M} \models \varphi(\bar{n}_1, \dots, \bar{n}_k)$ khi và chỉ khi $\mathfrak{N} \models \varphi[n_1, \dots, n_k]$. Khi đó định lý đầy đủ cho khẳng định. Cho $t$ là một hạng thức với các biến nằm trong $x_1, \dots, x_k$, và cho $m$ là giá trị của nó trong $\mathfrak{N}$ tại $n_1, \dots, n_k$. Theo phần 1 của @prop:pa-numerals và quy nạp theo $t$, $\mathsf{Q} \vdash t(\bar{n}_1, \dots, \bar{n}_k) = \bar{m}$. Vậy một công thức nguyên tử $t = u$ hay $t < u$ so sánh hai số hạng số trong $\mathfrak{M}$, và phần 2 và 4 của @prop:pa-numerals cho thấy $\mathfrak{M}$ cho cùng câu trả lời như $\mathfrak{N}$. Các bước cho các phép nối là trực tiếp.

Cho $\varphi$ là $\forall x < t \; \psi$, và cho $m$ là giá trị của $t$ như trên. Theo phần 3 của @prop:pa-numerals, các phần tử của $\mathfrak{M}$ nhỏ hơn $\bar{m}$ chính là các giá trị của $\bar{0}, \dots, \overline{m - 1}$. Vậy $\mathfrak{M} \models \varphi(\bar{n}_1, \dots, \bar{n}_k)$ khi và chỉ khi $\mathfrak{M} \models \psi(\bar{j}, \bar{n}_1, \dots, \bar{n}_k)$ với mỗi $j < m$. Theo giả thiết quy nạp, điều này đúng khi và chỉ khi $\mathfrak{N} \models \psi[j, n_1, \dots, n_k]$ với mỗi $j < m$, tức là khi và chỉ khi $\mathfrak{N} \models \varphi[n_1, \dots, n_k]$. Trường hợp $\exists x < t \; \psi$ giống hệt, với "một $j < m$ nào đó".
:::

Một công thức $\exists x \, \varphi$ với $\varphi$ bị chặn được gọi là một công thức $\Sigma_1$. Nếu một câu $\Sigma_1$ $\exists x \, \varphi(x)$ đúng trong $\mathfrak{N}$, thì $\mathfrak{N} \models \varphi[n]$ với một $n$ nào đó. Vậy $\mathsf{Q} \vdash \varphi(\bar{n})$ theo @prop:pa-delta-zero-absolute, và $\mathsf{Q} \vdash \exists x \, \varphi(x)$. Mỗi câu $\Sigma_1$ đúng là một định lý của $\mathsf{Q}$. Chương 11 dùng sự kiện này.

Chứng minh cho ta một thuật toán. Mỗi lượng từ bị chặn chạy trên hữu hạn số, nên giá trị chân lý của nó được tìm bằng cách thử từng số.

::: algorithm alg:pa-delta-zero (Chân lý của một công thức bị chặn)
Đầu vào: một công thức bị chặn $\varphi$ và các số cho các biến tự do của nó. Đầu ra: $\mathfrak{N} \models \varphi$ tại các số này hay không.

1. nếu $\varphi$ là nguyên tử, tính giá trị của hai hạng thức của nó trong $\mathbb{N}$ và so sánh chúng
2. nếu $\varphi$ là $\neg \varphi_1$ hay $(\varphi_1 \circ \varphi_2)$, quyết định các phần và kết hợp các câu trả lời
3. nếu $\varphi$ là $\forall x < t \; \psi$ hay $\exists x < t \; \psi$, tính giá trị $m$ của $t$, và lần lượt quyết định $\psi$ với $x = 0, 1, \dots, m - 1$; dừng ở $x$ đầu tiên quyết định được câu trả lời
:::

Hàm `Sat` của examples/F2/arith thực hiện thuật toán này. Bước 3 của nó như sau:

```go file=examples/F2/arith/delta0.go region=bounded
t, body, ok := bound(f)
if !ok {
    return false, fmt.Errorf("arith: the quantifier %s%s is not bounded", map[fol.Kind]string{fol.All: "∀", fol.Ex: "∃"}[f.Kind], f.Var)
}
n := Value(t, s) // the bound, computed before x changes
old, had := s[f.Var]
defer func() {
    if had {
        s[f.Var] = old
    } else {
        delete(s, f.Var)
    }
}()
for a := uint64(0); a < n; a++ {
    s[f.Var] = a
    v, err := Sat(body, s)
    if err != nil {
        return false, err
    }
    if v == (f.Kind == fol.Ex) { // a witness for ∃, or a counterexample for ∀
        return v, nil
    }
}
return f.Kind == fol.All, nil
```

Các bài kiểm thử so sánh `Sat` với phép tính trực tiếp, cho các công thức "chẵn", "nguyên tố" và "một số chính phương" và cho một công thức có bốn lượng từ bị chặn lồng nhau. Một công thức có lượng từ không bị chặn bị từ chối, vì nói chung không có phép tìm kiếm hữu hạn nào quyết định được nó.

::: check chk:pa-proves
1. Tiên đề quy nạp nào chứng minh $0 + x = x$ trong phần 1 của @prop:pa-add-commutative? Nêu công thức và các tham số của nó.
2. Viết một công thức bị chặn nói rằng "$x$ là một lũy thừa của $2$", tức là mỗi ước của $x$ khác $1$ đều chẵn, và $x \neq 0$.
3. $\forall x \, \exists y < S(x) \; (x = y + y \vee x = S(y + y))$ có phải là một công thức bị chặn không? Nó có đúng trong $\mathfrak{N}$ không? $\mathsf{PA}$ có chứng minh nó không?
:::
