---
title: Định lý phạm trù Baire
source: content/N3-real-analysis/09-baire/02-baire-theorem.md
source_hash: "85b5af9e"
translator: agent
reviewed_by: ""
---

Chứng minh trong @sec:cmpl-nested đã dựng một điểm tránh mọi số hạng của một dãy, bằng các hình cầu đóng lồng nhau trong một không gian đầy đủ. Cùng cách dựng đó cho một điểm nằm trong mỗi tập của đếm được các tập mở trù mật. Đây là định lý Baire.

::: theorem thm:baire-category (Định lý phạm trù Baire)
Cho $X$ là một không gian mêtric đầy đủ, và cho $U_1, U_2, U_3, \dots$ là các tập mở trù mật của $X$. Khi đó giao $\bigcap_{n \ge 1} U_n$ trù mật trong $X$.
:::

::: proof
Cho $W$ là một tập mở khác rỗng của $X$. Ta tìm một điểm của $\bigcap_n U_n$ trong $W$. Ta viết $\overline{B}(c, r) = \{ x : d(x, c) \le r \}$ cho hình cầu đóng. Nó là một tập đóng, có đường kính không quá $2r$. Nếu hình cầu mở $B(c, 2r)$ nằm trong một tập mở $V$ thì $\overline{B}(c, r) \subseteq V$.

Vì $U_1$ trù mật, nó giao với tập mở khác rỗng $W$, và $W \cap U_1$ là tập mở khác rỗng. Vậy nó chứa một hình cầu mở $B(c_1, 2r_1)$ với $0 < r_1 \le 1$. Đặt $B_1 = \overline{B}(c_1, r_1)$, khi đó $B_1 \subseteq W \cap U_1$.

Cho $n \ge 2$, và giả sử đã chọn được $B_{n-1} = \overline{B}(c_{n-1}, r_{n-1})$. Hình cầu mở $B(c_{n-1}, r_{n-1})$ là tập mở khác rỗng, và nó giao với tập trù mật $U_n$. Vậy tập mở $B(c_{n-1}, r_{n-1}) \cap U_n$ khác rỗng, và nó chứa một hình cầu mở $B(c_n, 2r_n)$ với $0 < r_n \le r_{n-1}/2$. Đặt $B_n = \overline{B}(c_n, r_n)$. Khi đó
$$ B_n \subseteq B_{n-1} \cap U_n , \qquad r_n \le 2^{1-n} . $$ {#eq:baire-nested}

Các tập $B_n$ khác rỗng, đóng và lồng nhau, và đường kính của chúng không quá $2r_n \to 0$. Vì $X$ đầy đủ, chúng có một điểm chung $x$ theo định lý giao Cantor (@thm:cmpl-cantor-intersection). Với mỗi $n$, $x \in B_n \subseteq U_n$ theo @eq:baire-nested, và $x \in B_1 \subseteq W$. Vậy $W$ giao với $\bigcap_n U_n$. Vì $W$ là một tập mở khác rỗng tùy ý, $\bigcap_n U_n$ trù mật.
:::

::: lean thm:baire-category
:::

@fig:baire-nested-balls minh họa cách dựng trong mặt phẳng, ở đó mỗi $U_n$ là phần bù của một đường cong. Các đường cong là tập đóng và không chứa hình tròn nào, nên phần bù của chúng là các tập mở trù mật. Mỗi hình cầu mới nằm trong hình cầu trước và không giao với đường cong tiếp theo.

::: figure fig:baire-nested-balls {fig=n3-baire-nested-balls width=0.8}
Chứng minh của @thm:baire-category trong mặt phẳng, với $U_n$ là phần bù của đường cong $C_n$. (a) Hình cầu $B_1$ không giao với đường cong $C_1$, và hình cầu $B_2$ bên trong nó không giao với $C_2$. (b) Hình vuông nét đứt của (a), phóng to: $B_3$ nằm trong $B_2$ và không giao với $C_3$, và $B_4$ nằm trong $B_3$ và không giao với $C_4$. Mỗi bán kính nhỏ hơn một nửa bán kính trước, nên các hình cầu thu lại về một điểm, điểm này không nằm trên đường cong nào.
:::

Chứng minh cần cả hai giả thiết. Trong không gian $\mathbb{Q}$, không đầy đủ, các tập $U_q = \mathbb{Q} \setminus \{q\}$ là mở, và trù mật vì không số hữu tỉ nào là điểm cô lập trong $\mathbb{Q}$. Có đếm được các tập như vậy, và giao của chúng là rỗng. Chứng minh cũng cần số tập là đếm được: trong $\mathbb{R}$, các tập mở trù mật $\mathbb{R} \setminus \{x\}$, mỗi tập cho một số thực $x$, có giao rỗng.

## Các dạng tương đương

Định lý có nhiều dạng. Chúng suy ra từ @thm:baire-category và @prop:baire-residual-dense-open.

::: corollary cor:baire-category (Các dạng của định lý phạm trù Baire)
Cho $X$ là một không gian mêtric đầy đủ khác rỗng.

1. Mỗi tập phần dư của $X$ trù mật trong $X$. Đặc biệt nó khác rỗng.
2. Không tập mở khác rỗng nào của $X$ là tập gầy trong $X$. Đặc biệt $X$ không gầy trong chính nó.
3. Nếu $X = \bigcup_{n \ge 1} F_n$ với mỗi $F_n$ đóng thì tập mở $\bigcup_n \operatorname{int} F_n$ trù mật trong $X$. Đặc biệt có một $F_n$ có phần trong khác rỗng.
:::

::: proof
1. Một tập phần dư chứa một giao $\bigcap_n U_n$ của các tập mở trù mật theo @prop:baire-residual-dense-open. Giao này trù mật theo @thm:baire-category, và mỗi tập chứa nó cũng vậy. Một tập con trù mật của một không gian khác rỗng thì khác rỗng.
2. Giả sử $U$ là tập mở, khác rỗng và gầy. Khi đó $X \setminus U$ là tập phần dư, nên nó trù mật theo phần 1. Nhưng nó không giao với tập mở khác rỗng $U$, mâu thuẫn với tính trù mật của nó.
3. Tập $A_n = F_n \setminus \operatorname{int} F_n$ là tập đóng, vì là giao của $F_n$ với tập đóng $X \setminus \operatorname{int} F_n$. Phần trong của nó rỗng: một tập mở nằm trong $A_n$ thì nằm trong $F_n$, nên nằm trong $\operatorname{int} F_n$, và nó cũng không giao với $\operatorname{int} F_n$. Vậy mỗi $A_n$ không đâu trù mật. Cho $V$ là tập mở $X \setminus \overline{\bigcup_n \operatorname{int} F_n}$. Mỗi điểm của $V$ nằm trong một $F_n$ nào đó và không nằm trong $\operatorname{int} F_n$ nào, nên nó nằm trong một $A_n$ nào đó. Vậy $V \subseteq \bigcup_n A_n$ là tập gầy, và $V = \varnothing$ theo phần 2. Điều này nói rằng $\bigcup_n \operatorname{int} F_n$ trù mật.
:::

::: lean cor:baire-category
:::

Phần 3 là dạng mà phần lớn các ứng dụng dùng. Một không gian đầy đủ được phủ bởi đếm được các tập đóng thì có một hình cầu nằm trong một tập trong số đó. Các ứng dụng ở những mục sau chọn các tập đóng $F_n$ bằng một cận phụ thuộc số $n$, rồi phần 3 cho một hình cầu trên đó cận ấy đúng.

## Không gian Baire

Kết luận của @thm:baire-category chỉ nói về các tập mở và các tập trù mật. Nó đúng trong một số không gian không đầy đủ, và nó được đặt tên.

::: definition def:baire-space (Không gian Baire)
Một không gian mêtric $X$ là một **không gian Baire** khi mỗi giao đếm được của các tập mở trù mật của $X$ đều trù mật trong $X$.
:::

::: lean def:baire-space
:::

Vậy @thm:baire-category nói rằng mỗi không gian mêtric đầy đủ là một không gian Baire. Các chứng minh của @prop:baire-residual-dense-open và @cor:baire-category chỉ dùng tính chất này, nên hệ quả đúng trong mỗi không gian Baire khác rỗng.

::: example ex:baire-spaces (Các không gian Baire)
1. Các không gian $\mathbb{R}^n$, $C[a, b]$ với khoảng cách đều (@cor:cmpl-continuous-functions), các không gian Banach của Chương 7, và các tập con đóng của những không gian này đều đầy đủ (@thm:cmpl-closed-subspace). Vậy chúng là các không gian Baire.
2. Không gian $\mathbb{Q}$ không phải là một không gian Baire, như đã chỉ ra ở trên. Nó gầy trong chính nó (@ex:baire-meagre).
3. Khoảng $(0, 1)$ với khoảng cách $|x - y|$ không đầy đủ. Ánh xạ $h(t) = \tan(\pi t - \tfrac{\pi}{2})$ là một song ánh liên tục lên $\mathbb{R}$ có nghịch đảo liên tục. Nó biến tập mở thành tập mở và tập trù mật thành tập trù mật, theo cả hai chiều. Vậy $(0, 1)$ là một không gian Baire, vì $\mathbb{R}$ là một không gian Baire.
:::

Ví dụ 3 cho thấy tính chất Baire là một tính chất của các tập mở, còn tính đầy đủ phụ thuộc vào mêtric. Một định lý của Alexandroff, được chứng minh trong Chương 1 của [@kechris1995], nói rằng mỗi tập con $G_\delta$ của một không gian mêtric đầy đủ có một mêtric đầy đủ với cùng các tập mở. Vậy mỗi tập như vậy là một không gian Baire.

## Phạm trù và kích thước

Theo ngôn ngữ của Baire, một tập gầy thuộc phạm trù thứ nhất, và một tập không gầy thuộc phạm trù thứ hai. Định lý nói rằng một không gian đầy đủ khác rỗng thuộc phạm trù thứ hai trong chính nó, và điều này giải thích tên gọi của định lý. Một tập gầy là nhỏ, và một tập phần dư là lớn, theo một nghĩa khác với kích thước tính bằng cách đếm. Tập Cantor không đếm được và gầy. Chương 13 giới thiệu một nghĩa thứ ba, các tập có độ đo không. Hai nghĩa này không trùng nhau, và sách của Oxtoby so sánh chúng [@oxtoby1980].

::: check chk:baire-theorem
1. Trong chứng minh của @thm:baire-category, vì sao dùng các hình cầu đóng $B_n$ mà không dùng các hình cầu mở $B(c_n, r_n)$?
2. Đặt $F_n = [\tfrac1n, 1]$ với $n \ge 1$, cùng với $F_0 = \{0\}$. Các tập đóng này phủ $[0, 1]$. Những tập nào trong số đó có phần trong khác rỗng?
3. Tập $\mathbb{N}$ với khoảng cách $|m - n|$ có phải là một không gian Baire không?
:::
