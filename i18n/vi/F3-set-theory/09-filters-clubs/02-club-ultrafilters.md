---
title: Siêu lọc
source: content/F3-set-theory/09-filters-clubs/02-club-ultrafilters.md
source_hash: "04e89b09"
translator: agent
reviewed_by: ""
---

Một bộ lọc nói rằng một số tập là lớn. Nó không nhất thiết quyết định về mỗi tập. Bộ lọc Fréchet trên $\omega$ không chứa tập các số chẵn, cũng không chứa tập các số lẻ. Một siêu lọc quyết định về mỗi tập.

::: definition def:club-ultrafilter (Siêu lọc)
Một **siêu lọc** trên $S$ là một bộ lọc $U$ trên $S$ sao cho $A \in U$ hoặc $S \setminus A \in U$ với mỗi $A \subseteq S$.
:::

::: lean def:club-ultrafilter
:::

Không thể cả hai: $A \cap (S \setminus A) = \emptyset$, và một bộ lọc không chứa $\emptyset$. Vậy một siêu lọc chia các tập con của $S$ thành các tập lớn và các tập nhỏ, và phần bù của một tập lớn là nhỏ. Với mỗi điểm $a \in S$, bộ lọc chính $\langle \{a\} \rangle$ là một siêu lọc. Nó chứa $A$ nếu $a \in A$, và chứa $S \setminus A$ nếu $a \notin A$. Ta gọi nó là *siêu lọc chính tại* $a$. @fig:club-ultrafilter-choice cho thấy sự lựa chọn mà một siêu lọc thực hiện.

::: figure fig:club-ultrafilter-choice {fig=f3-club-ultrafilter-choice width=0.75}
Một tập $S$ được cắt thành một tập con $A$ và phần bù $S \setminus A$ của nó. Một siêu lọc $U$ chứa đúng một trong hai phần, ở đây là $A$, được tô màu. Nếu bạn cắt $A$ một lần nữa, $U$ chứa đúng một trong hai phần mới.
:::

F2, Chương 2 định nghĩa lọc và siêu lọc trong một đại số Boole (@def:bool-filter, @def:bool-ultrafilter). Các tập con của $S$ tạo thành một đại số Boole, và trên đó hai định nghĩa trùng với định nghĩa của ta. Mệnh đề sau cho hai dạng khác của định nghĩa.

::: proposition prop:club-ultrafilter-char (Ba dạng của một siêu lọc)
Cho $U$ là một bộ lọc trên $S$. Các phát biểu sau là tương đương.

1. $U$ là một siêu lọc.
2. $U$ là một bộ lọc tối đại: không có bộ lọc nào trên $S$ chứa $U$ như một tập con thực sự.
3. Với mọi $A, B \subseteq S$, nếu $A \cup B \in U$ thì $A \in U$ hoặc $B \in U$.
:::

::: proof
*1 kéo theo 3.* Cho $A \cup B \in U$ và $A \notin U$. Khi đó $S \setminus A \in U$, nên $(A \cup B) \cap (S \setminus A) \in U$. Tập này là một tập con của $B$, nên $B \in U$.

*3 kéo theo 1.* Với mỗi $A \subseteq S$, $A \cup (S \setminus A) = S \in U$. Vậy $A \in U$ hoặc $S \setminus A \in U$.

*1 kéo theo 2.* Cho $G$ là một bộ lọc với $U \subseteq G$, và cho $A \in G$. Nếu $A \notin U$ thì $S \setminus A \in U \subseteq G$, và $\emptyset = A \cap (S \setminus A) \in G$, mâu thuẫn. Vậy $G = U$.

*2 kéo theo 1.* Cho $U$ tối đại, và giả sử $S \setminus A \notin U$. Mỗi $B \in U$ giao với $A$: nếu $B \cap A = \emptyset$ thì $B \subseteq S \setminus A$, và $S \setminus A \in U$. Giao của hữu hạn phần tử của $U$ thuộc $U$. Vậy $U \cup \{A\}$ có tính chất giao hữu hạn, và bộ lọc mà nó sinh ra chứa $U$ và $A$. Do tính tối đại, bộ lọc này là $U$, nên $A \in U$.
:::

::: lean prop:club-ultrafilter-char
:::

::: proposition prop:club-finite-principal (Siêu lọc chính)
Một siêu lọc $U$ trên $S$ là bộ lọc chính khi và chỉ khi nó chứa một tập hữu hạn. Khi đó $U = \langle \{a\} \rangle$ với một điểm $a \in S$. Đặc biệt, mỗi siêu lọc trên một tập hữu hạn là bộ lọc chính.
:::

::: proof
Cho $U = \langle A \rangle$ là một siêu lọc, và cho $a \in A$. Nếu $A$ có một điểm thứ hai $b$ thì cả $\{a\}$ lẫn $S \setminus \{a\}$ đều không chứa $A$. Vậy $A = \{a\}$, và $A$ hữu hạn.

Ngược lại, cho $A \in U$ hữu hạn. Khi đó $A \ne \emptyset$, nên $A = \{a_1\} \cup \dots \cup \{a_k\}$ với $k \ge 1$. Theo phần 3 của @prop:club-ultrafilter-char và quy nạp theo $k$, có một $\{a_i\}$ thuộc $U$. Khi đó $\langle \{a_i\} \rangle \subseteq U$. Bộ lọc $\langle \{a_i\} \rangle$ là một siêu lọc, nên nó tối đại theo phần 2, và $U = \langle \{a_i\} \rangle$.
:::

::: lean prop:club-finite-principal
:::

Vậy một tập có $n$ điểm có đúng $n$ siêu lọc. Trên một tập vô hạn, một siêu lọc không chính không chứa tập hữu hạn nào, nên nó chứa mỗi tập có phần bù hữu hạn: nó chứa bộ lọc Fréchet. Định lý sau chỉ ra rằng những siêu lọc như thế tồn tại. Nó cần tiên đề chọn, thông qua bổ đề Zorn.

::: theorem thm:club-ultrafilter-exists (Bổ đề siêu lọc)
Giả sử tiên đề chọn. Mỗi bộ lọc $F$ trên $S$ nằm trong một siêu lọc trên $S$.
:::

::: proof
Gọi $P$ là tập các bộ lọc trên $S$ chứa $F$, sắp thứ tự theo quan hệ bao hàm. Nó chứa $F$. Cho $C$ là một xích trong $P$. Nếu $C$ rỗng thì $F$ là một cận trên của $C$. Nếu không, gọi $G$ là hợp các phần tử của $C$. Khi đó $G$ chứa $F$, nên $S \in G$, và $\emptyset \notin G$, vì $\emptyset$ không thuộc phần tử nào của $C$. Nếu $A \in G$ và $A \subseteq B$ thì $A$ thuộc một phần tử $H$ của $C$, nên $B \in H \subseteq G$. Nếu $A, B \in G$ thì $A \in H_1$ và $B \in H_2$ với các phần tử của $C$. Vì $C$ là một xích, một trong hai chứa cái kia, và $A \cap B$ thuộc cái lớn hơn. Vậy $G$ là một bộ lọc, và nó là một cận trên của $C$ trong $P$.

Theo bổ đề Zorn (@thm:cho-zorn), $P$ có một phần tử tối đại $U$. Mỗi bộ lọc chứa $U$ đều chứa $F$, nên nó thuộc $P$, và nó bằng $U$. Vậy $U$ là một bộ lọc tối đại trên $S$, và là một siêu lọc theo @prop:club-ultrafilter-char.
:::

::: lean thm:club-ultrafilter-exists
:::

Hãy áp dụng định lý cho bộ lọc Fréchet trên $\omega$. Kết quả là một siêu lọc $U$ chứa mỗi tập có phần bù hữu hạn. Nó không chứa tập hữu hạn $A$ nào, vì $\omega \setminus A \in U$. Theo @prop:club-finite-principal, $U$ không chính. Cùng lập luận đó đúng trên mỗi tập vô hạn.

Chứng minh không cho bạn biết những tập nào thuộc $U$. Gọi $E$ là tập các số chẵn, và $\mathcal{F}$ là bộ lọc Fréchet. Cả $\mathcal{F} \cup \{E\}$ lẫn $\mathcal{F} \cup \{\omega \setminus E\}$ đều có tính chất giao hữu hạn. Vậy có một siêu lọc không chính chứa $E$, và một siêu lọc khác chứa các số lẻ. Chứng minh dùng một hàm chọn thông qua bổ đề Zorn, và nó không cho quy tắc nào quyết định một tập cho trước có thuộc $U$ hay không. Theo nghĩa này, ta không thể viết ra một siêu lọc không chính: mỗi siêu lọc như thế trong cuốn sách này đều đến từ @thm:club-ultrafilter-exists.

*Các siêu lọc trên một tập hữu hạn.* Chương trình của Mục 9.1 cũng liệt kê các siêu lọc. Nó giữ lại các bộ lọc quyết định về mỗi tập.

::: algorithm alg:club-ultrafilters (Các siêu lọc trên một tập hữu hạn)
1. đầu vào: một số $n \le 4$
2. với mỗi bộ lọc $F$ trên $S = \{0, \dots, n - 1\}$, lấy từ @alg:club-filters:
3. | nếu $A \in F$ hoặc $S \setminus A \in F$ với mỗi $A \subseteq S$:
4. | | xuất ra $F$
:::

Trong Go, phần bù của tập có mã `a` có mã `full&^a`, trong đó `full` là mã của $S$:

```go file=examples/F3/filter/filter.go region=ultra
if !IsFilter(n, f) {
    return false
}
full := uint(1)<<n - 1
for a := uint(0); a <= full; a++ {
    if !f.Has(a) && !f.Has(full&^a) { // neither a nor S \ a
        return false
    }
}
return true
```

Với $n = 0, \dots, 4$, chương trình tìm được $n$ siêu lọc. Các phép kiểm thử kiểm tra rằng giao các phần tử của mỗi siêu lọc có đúng một điểm, như @prop:club-finite-principal nói.

::: check chk:club-ultrafilters
1. Hãy liệt kê các siêu lọc trên $\{a, b, c\}$, và các phần tử của mỗi siêu lọc.
2. Cho $U$ là một siêu lọc không chính trên $\omega$. Tập nào sau đây chắc chắn thuộc $U$? (a) $\omega \setminus \{5\}$. (b) $\{n : n \ge 100\}$. (c) Các số chẵn. (d) Các số nguyên tố.
3. Hãy chỉ ra rằng phần 3 của @prop:club-ultrafilter-char không đúng với bộ lọc Fréchet trên $\omega$.
:::
