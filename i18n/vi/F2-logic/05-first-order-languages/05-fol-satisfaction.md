---
title: Sự thỏa mãn
source: content/F2-logic/05-first-order-languages/05-fol-satisfaction.md
source_hash: "c591f8f7"
translator: agent
reviewed_by: ""
---

Một cấu trúc cho nghĩa các ký hiệu của một ngôn ngữ, nhưng không cho nghĩa các biến. Công thức $x < y$ đúng trong $(\mathbb{N}, <)$ với một số giá trị của $x$ và $y$ và sai với các giá trị khác. Vậy trước hết ta cố định giá trị cho các biến. Khi đó giá trị của mỗi hạng thức và chân lý của mỗi công thức suy ra bằng đệ quy, như giá trị $\overline{v}(\varphi)$ của một công thức mệnh đề suy ra từ một phép gán chân trị $v$.

## Phép gán biến và giá trị của hạng thức

::: definition def:fol-assignment (Phép gán biến)
Cho $\mathfrak{A}$ là một cấu trúc có miền $A$. Một **phép gán biến** cho $\mathfrak{A}$ là một hàm $s$ từ tập các biến vào $A$. Với một biến $x$ và một phần tử $a \in A$, phép gán $s(x \mid a)$ là phép gán trùng với $s$ tại mỗi biến khác $x$ và nhận giá trị $a$ tại $x$.
:::

::: lean def:fol-assignment
:::

Vậy $s(x \mid a)(x) = a$, và $s(x \mid a)(y) = s(y)$ với $y \neq x$. Phép gán $s(x \mid a)(y \mid b)$ đổi $x$ trước rồi đổi $y$. Khi $x \neq y$, thứ tự của hai lần đổi không quan trọng, và $s(x \mid a)(y \mid b) = s(y \mid b)(x \mid a)$. Khi $x = y$, lần đổi thứ hai thắng: $s(x \mid a)(x \mid b) = s(x \mid b)$.

::: proposition prop:fol-term-value (Giá trị của một hạng thức)
Cho $\mathfrak{A}$ là một cấu trúc và $s$ là một phép gán cho $\mathfrak{A}$. Có đúng một hàm $t \mapsto t^{\mathfrak{A}}[s]$ từ các hạng thức vào $A$ thỏa:

1. $x^{\mathfrak{A}}[s] = s(x)$ với mỗi biến $x$;
2. $c^{\mathfrak{A}}[s] = c^{\mathfrak{A}}$ với mỗi ký hiệu hằng $c$;
3. $(f t_1 \cdots t_n)^{\mathfrak{A}}[s] = f^{\mathfrak{A}}(t_1^{\mathfrak{A}}[s], \dots, t_n^{\mathfrak{A}}[s])$ với mỗi ký hiệu hàm $n$ ngôi $f$ và các hạng thức $t_1, \dots, t_n$.
:::

::: proof
Ba mệnh đề định nghĩa giá trị bằng đệ quy theo hạng thức. Theo @thm:fol-unique-readability mỗi hạng thức có đúng một trong ba dạng, và các phần của nó được xác định, nên phép đệ quy cho đúng một hàm, như trong chứng minh của @thm:plf-recursion-formulas.
:::

::: lean prop:fol-term-value
:::

Phần tử $t^{\mathfrak{A}}[s]$ là *giá trị* của $t$ trong $\mathfrak{A}$ dưới $s$. Với hạng thức $(x + S(0)) \cdot y$ của @ex:fol-term trong $\mathfrak{N}$, với $s(x) = 2$ và $s(y) = 3$, các mệnh đề cho $0^{\mathfrak{N}}[s] = 0$, rồi $S(0)^{\mathfrak{N}}[s] = 1$, rồi $(x + S(0))^{\mathfrak{N}}[s] = 3$, và giá trị là $3 \cdot 3 = 9$. Phép tính đi theo cây cấu tạo của @fig:fol-term-tree từ các lá lên gốc. Trong cấu trúc $\mathfrak{A}$ của @fig:fol-structure-tables hạng thức đóng $f(f(c))$ có giá trị $f^{\mathfrak{A}}(f^{\mathfrak{A}}(0)) = f^{\mathfrak{A}}(1) = 2$ dưới mỗi phép gán.

## Định nghĩa của Tarski

::: definition def:fol-satisfaction (Sự thỏa mãn)
Cho $\mathfrak{A}$ là một $\mathcal{L}$-cấu trúc. **Quan hệ thỏa mãn** $\mathfrak{A} \models \varphi[s]$, đọc là “$\mathfrak{A}$ thỏa mãn $\varphi$ dưới $s$”, giữa các công thức $\varphi$ của $\mathcal{L}$ và các phép gán $s$ cho $\mathfrak{A}$, được định nghĩa bằng đệ quy theo $\varphi$:

1. $\mathfrak{A} \models \bot[s]$ không đúng với $s$ nào;
2. $\mathfrak{A} \models (t_1 = t_2)[s]$ khi $t_1^{\mathfrak{A}}[s] = t_2^{\mathfrak{A}}[s]$;
3. $\mathfrak{A} \models R(t_1, \dots, t_n)[s]$ khi $(t_1^{\mathfrak{A}}[s], \dots, t_n^{\mathfrak{A}}[s]) \in R^{\mathfrak{A}}$;
4. $\mathfrak{A} \models \neg \psi[s]$ khi không có $\mathfrak{A} \models \psi[s]$;
5. $\mathfrak{A} \models (\psi \wedge \chi)[s]$ khi $\mathfrak{A} \models \psi[s]$ và $\mathfrak{A} \models \chi[s]$, và tương tự với các bảng chân trị của $\vee$, $\to$ và $\leftrightarrow$;
6. $\mathfrak{A} \models \forall x \, \psi[s]$ khi $\mathfrak{A} \models \psi[s(x \mid a)]$ với mỗi $a \in A$;
7. $\mathfrak{A} \models \exists x \, \psi[s]$ khi $\mathfrak{A} \models \psi[s(x \mid a)]$ với một $a \in A$ nào đó.
:::

::: lean def:fol-satisfaction
:::

Các mệnh đề 1 tới 5 là các quy tắc mệnh đề của @thm:plf-valuation-extension, với các công thức nguyên tử thay cho các biến. Các mệnh đề 6 và 7 là mới. Chúng đổi phép gán: để quyết định $\forall x \, \psi$ dưới $s$, ta quyết định $\psi$ dưới nhiều phép gán khác, mỗi phép gán cho một phần tử của $A$. Vậy phép đệ quy định nghĩa, với mỗi công thức $\psi$, tập mọi phép gán thỏa mãn $\psi$, và nó làm vậy cho mọi phép gán cùng một lúc. Định nghĩa là một phép đệ quy theo công thức theo nghĩa của @thm:plf-recursion-formulas, với giá trị trong các tập phép gán, và @prop:fol-formula-readability làm cho nó được xác định tốt.

Định nghĩa giải thích các lượng từ bằng các chữ “với mỗi” và “với một nào đó” của siêu ngôn ngữ, mà F1 đã dùng. Nó không quy chúng về thứ gì đơn giản hơn. Mục đích của nó khác: nó cố định, một lần cho mọi công thức, chân lý trong một cấu trúc là gì, để ta có thể chứng minh các định lý về mọi công thức bằng quy nạp.

::: example ex:fol-satisfaction (Các câu trong hai cấu trúc hữu hạn)
Trong cấu trúc $\mathfrak{A}$ của @fig:fol-structure-tables:

1. $\mathfrak{A} \models \forall x \, R(x, f(x))$, vì các cặp $(a, f^{\mathfrak{A}}(a))$ là $(0, 1)$, $(1, 2)$, $(2, 3)$ và $(3, 1)$, và mỗi cặp đều thuộc $R^{\mathfrak{A}}$.
2. $\mathfrak{A} \models \exists x \, \forall y \, \neg R(y, x)$, với nhân chứng $x = 0$: cột $0$ của bảng $R^{\mathfrak{A}}$ không có số $1$ nào.
3. $\mathfrak{A} \models \forall x \, \neg (f(x) = c)$, vì $f^{\mathfrak{A}}$ nhận các giá trị $1$, $2$, $3$ và $1$, và không bao giờ nhận $0$. Vậy $\mathfrak{A} \models \forall x \, \exists y \, (f(y) = x)$ sai tại $x = 0$: hàm $f^{\mathfrak{A}}$ không toàn ánh.
4. $\mathfrak{A} \models \forall x \, \forall y \, (R(x, y) \to R(y, x))$ sai tại $x = 0$ và $y = 1$.

Trong đồ thị $\mathfrak{G}$ của @fig:fol-digraph-structure, mỗi đỉnh có một cạnh đi ra, nên $\mathfrak{G} \models \forall x \, \exists y \, E(x, y)$. Đỉnh $d$ không có cạnh đi vào, nên $\forall y \, \exists x \, E(x, y)$ sai trong $\mathfrak{G}$. Thứ tự của các lượng từ là quan trọng.
:::

@fig:fol-satisfaction-recursion cho thấy phép đệ quy hoạt động trên $\forall x \, \exists y \, (x < y)$ trong thứ tự trên bốn phần tử. Mỗi $\forall$ và mỗi $\exists$ rẽ nhánh trên miền, và các lá là các công thức nguyên tử dưới các phép gán đầy đủ.

::: figure fig:fol-satisfaction-recursion {fig=f2-fol-satisfaction-recursion width=0.95}
Sự thỏa mãn của $\forall x \, \exists y \, (x < y)$ trong $(\{0, 1, 2, 3\}, <)$. Gốc rẽ nhánh theo giá trị $a$ của $x$, và mỗi nút $\exists y$ rẽ nhánh theo giá trị $b$ của $y$. Một lá là công thức nguyên tử $x < y$ dưới $s(x \mid a)(y \mid b)$, đúng hoặc sai. Nút $\exists y$ đúng khi một trong các lá của nó đúng. Với $a = 3$ không lá nào đúng, nên gốc sai.
:::

## Chỉ các biến tự do là quan trọng

Chân lý của $\exists y \, (x < y)$ dưới $s$ phụ thuộc vào $s(x)$ và không vào gì khác: giá trị $s(y)$ bị thay thế ở mệnh đề 7, và các biến khác không xuất hiện. Điều này đúng một cách tổng quát.

::: theorem thm:fol-coincidence (Bổ đề trùng khớp)
Cho $\mathfrak{A}$ là một cấu trúc, $\varphi$ là một công thức, và $s_1$ và $s_2$ là các phép gán trùng nhau trên $\operatorname{FV}(\varphi)$. Khi đó $\mathfrak{A} \models \varphi[s_1]$ khi và chỉ khi $\mathfrak{A} \models \varphi[s_2]$.
:::

::: proof
Trước hết ta cần cùng sự kiện cho hạng thức: nếu $s_1$ và $s_2$ trùng nhau trên $\operatorname{var}(t)$, thì $t^{\mathfrak{A}}[s_1] = t^{\mathfrak{A}}[s_2]$. Nó suy ra bằng quy nạp theo hạng thức (@exr:fol-coincidence-terms). Giờ ta chứng minh khẳng định bằng quy nạp theo $\varphi$, cho mọi cặp $s_1$, $s_2$ cùng một lúc.

Với một công thức nguyên tử $R(t_1, \dots, t_n)$, tập $\operatorname{FV}(\varphi)$ chứa $\operatorname{var}(t_i)$ với mỗi $i$ theo @lem:fol-free-variables. Vậy $t_i^{\mathfrak{A}}[s_1] = t_i^{\mathfrak{A}}[s_2]$ với mỗi $i$, và hai vế của mệnh đề 3 như nhau. Các công thức $t_1 = t_2$ và $\bot$ tương tự. Các phép nối suy ra từ giả thiết quy nạp, vì $\operatorname{FV}(\psi)$ và $\operatorname{FV}(\chi)$ là các tập con của $\operatorname{FV}((\psi \circ \chi))$.

Cho $\varphi = \forall x \, \psi$, để $\operatorname{FV}(\varphi) = \operatorname{FV}(\psi) \setminus \{x\}$. Với mỗi $a \in A$, các phép gán $s_1(x \mid a)$ và $s_2(x \mid a)$ trùng nhau trên $\operatorname{FV}(\psi)$: tại $x$ cả hai có giá trị $a$, và tại mỗi biến khác của $\operatorname{FV}(\psi)$ chúng trùng với $s_1$ và $s_2$, mà hai phép gán này trùng nhau ở đó. Theo giả thiết quy nạp $\mathfrak{A} \models \psi[s_1(x \mid a)]$ khi và chỉ khi $\mathfrak{A} \models \psi[s_2(x \mid a)]$, với mỗi $a$. Vậy hai điều kiện của mệnh đề 6 như nhau. Trường hợp $\exists x \, \psi$ giống vậy với mệnh đề 7.
:::

::: lean thm:fol-coincidence
:::

Với một câu $\sigma$ tập $\operatorname{FV}(\sigma)$ là rỗng, nên mọi phép gán đều trùng nhau trên nó. Khi đó hoặc mỗi phép gán thỏa mãn $\sigma$ hoặc không phép gán nào thỏa mãn. Ta viết $\mathfrak{A} \models \sigma$, và nói rằng $\sigma$ *đúng* trong $\mathfrak{A}$, khi mỗi phép gán thỏa mãn $\sigma$, và nói rằng $\sigma$ sai trong $\mathfrak{A}$ trong trường hợp ngược lại. Vậy một câu đúng hoặc sai trong một cấu trúc, như một mệnh đề của F1 đúng hoặc sai.

Với một công thức $\varphi(x_1, \dots, x_n)$ và các phần tử $a_1, \dots, a_n \in A$, ta viết $\mathfrak{A} \models \varphi[a_1, \dots, a_n]$ khi $\mathfrak{A} \models \varphi[s]$ với một phép gán $s$ có $s(x_i) = a_i$ với mỗi $i$. Theo @thm:fol-coincidence cách chọn $s$ tại các biến khác không quan trọng. Chẳng hạn, $\mathfrak{N} \models \exists z \, (x + S(z) = y)[2, 5]$ với nhân chứng $z = 2$, và tổng quát $\mathfrak{N} \models \exists z \, (x + S(z) = y)[a, b]$ đúng khi $a < b$. Công thức định nghĩa thứ tự chỉ bằng $+$ và $S$. Chương 9 nghiên cứu các tập mà công thức định nghĩa theo cách này.

## Sự thỏa mãn bằng chương trình

Với một cấu trúc hữu hạn, định nghĩa là một thuật toán. Mỗi mệnh đề hỏi hữu hạn câu hỏi về các công thức nhỏ hơn, và các mệnh đề 6 và 7 lần lượt thử từng phần tử.

::: algorithm alg:fol-eval (Sự thỏa mãn trong một cấu trúc hữu hạn)
Đầu vào: một cấu trúc hữu hạn $\mathfrak{A}$ có miền $\{0, 1, \dots, n - 1\}$, một công thức $\varphi$, và một phép gán $s$ trên các biến của $\varphi$. Đầu ra: liệu có $\mathfrak{A} \models \varphi[s]$ hay không.

1. nếu $\varphi$ là nguyên tử, tính giá trị các hạng thức của nó theo @prop:fol-term-value và kiểm tra mệnh đề 2 hoặc 3; $\bot$ cho sai
2. nếu $\varphi$ là $\neg \psi$ hoặc $(\psi \circ \chi)$, tính $\psi$ và $\chi$ dưới $s$ và áp dụng bảng chân trị của phép nối
3. nếu $\varphi$ là $\exists x \, \psi$: với $a = 0, 1, \dots, n - 1$, tính $\psi$ dưới $s(x \mid a)$, và trả về đúng tại $a$ đầu tiên cho đúng; trả về sai nếu không có giá trị nào như vậy
4. nếu $\varphi$ là $\forall x \, \psi$: với $a = 0, 1, \dots, n - 1$, tính $\psi$ dưới $s(x \mid a)$, và trả về sai tại $a$ đầu tiên cho sai; trả về đúng nếu không có giá trị nào như vậy
:::

Một công thức con của $\varphi$ nằm dưới $k$ lượng từ được tính nhiều nhất $n^k$ lần, mỗi lần cho một cách chọn giá trị của $k$ biến đó. Vậy thuật toán tính nhiều nhất $|\varphi| \cdot n^{\operatorname{qd}(\varphi)}$ công thức con, trong đó $|\varphi|$ là độ dài của $\varphi$. Chi phí tăng nhanh theo độ sâu lượng từ: một câu có bốn lượng từ lồng nhau trên một cấu trúc có $100$ phần tử cần tới $10^8$ bước. Hàm `Sat` của examples/F2/fol thực hiện thuật toán. Phần của nó cho các lượng từ đổi ánh xạ `s` tại chỗ, và khôi phục giá trị cũ ở cuối:

```go file=examples/F2/fol/eval.go region=eval
want := f.Kind == Ex // ∃ looks for an element that satisfies the body, ∀ for one that does not
old, had := s[f.Var]
found := false
for a := 0; a < m.N && !found; a++ {
    s[f.Var] = a // the assignment s(x | a)
    found = m.Sat(f.A, s) == want
}
if had {
    s[f.Var] = old
} else {
    delete(s, f.Var)
}
return found == want
```

Các bài kiểm thử kiểm tra các câu của @ex:fol-satisfaction. Trong $\mathbb{Z}_5$ chúng xác nhận rằng $\forall x \, (\neg (x = 0) \to \exists y \, (x \cdot y = 1))$ và $\forall x \, \forall y \, (x \cdot y = 0 \to (x = 0 \vee y = 0))$ đúng, và rằng $\forall x \, \exists y \, (y \cdot y = x)$ sai, vì $2$ không phải là một số chính phương theo môđun $5$.

Với một cấu trúc vô hạn, các mệnh đề 6 và 7 chạy trên vô hạn phần tử, và định nghĩa không cho thuật toán nào. Đây không phải là một khiếm khuyết của định nghĩa. Chương 11 chỉ ra rằng tập các câu đúng trong $\mathfrak{N}$ thậm chí không định nghĩa được bằng một công thức của số học.

::: check chk:fol-satisfaction
1. Trong $\mathfrak{A}$, hãy quyết định $\exists x \, R(x, x)$ và $\forall x \, (\neg (x = c) \to \exists y \, R(y, x))$.
2. Trong $\mathfrak{G}$, hãy quyết định $\forall x \, \forall y \, (E(x, y) \to \neg E(y, x))$ và $\exists x \, \forall y \, \neg E(y, x)$.
3. Cho $s(x) = 1$ và $s(y) = 0$ trong $(\{0, 1, 2, 3\}, <)$. Hãy quyết định $\exists y \, (x < y)[s]$ và $(x < y)[s]$, và giải thích vì sao hai câu trả lời khác nhau ở cách dùng $s(y)$.
:::
