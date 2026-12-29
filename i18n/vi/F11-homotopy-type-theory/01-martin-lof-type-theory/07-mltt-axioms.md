---
title: "Tiên đề và lược đồ quy tắc của cuốn sách này"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/07-mltt-axioms.md
source_hash: "466916ac"
translator: agent
reviewed_by: ""
---

Mục này phát biểu lý thuyết kiểu của cuốn sách, một lần cho tất cả. Các chương sau dẫn về chỗ này và không phát biểu lại.

Nền là lý thuyết kiểu Martin-Löf với các phần trong những mục trước: các hàm phụ thuộc và các cặp phụ thuộc, các kiểu hữu hạn, $\mathbb{N}$, $\mathbb{Z}$, các kiểu đồng nhất và các vũ trụ. Cuốn sách thêm vào đó một tiên đề và ba lược đồ quy tắc cho các kiểu quy nạp bậc cao. Vũ trụ mệnh đề của F7 và của Lean, cùng tính không phân biệt chứng minh theo định nghĩa của nó, không thuộc lý thuyết này (@sec:mltt-judgements).

## Bảng của lý thuyết

Với mỗi phần của lý thuyết, bảng cho biết điều gì đúng theo phán đoán và điều gì chỉ đúng nhờ một đường. Một phán đoán đúng nhờ phép tính, và bộ kiểm tra tự tìm ra nó. Một phát biểu ở cột bên phải cần một chứng minh, tức một phần tử của một kiểu đồng nhất.

| Phần | Điều đúng theo phán đoán | Điều chỉ đúng nhờ một đường |
| --- | --- | --- |
| $\Pi$ | $\beta$ và $\eta$ | đẳng thức của hai hàm suy ra từ một đồng luân (Chương 4) |
| $\Sigma$ | các phép chiếu của một cặp | $\eta$, tức là $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$, theo @prop:mltt-sigma-eta |
| $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, $+$, $\mathbb{N}$, $\mathbb{Z}$ | các quy tắc của hàm khử trên mỗi hàm tạo | tính duy nhất của hàm khử |
| $\mathbb{Z}$ | các hàm tạo $\mathrm{zero}$, $\mathrm{pos}(n)$ cho $n + 1$ và $\mathrm{neg}(n)$ cho $-(n + 1)$ | $\mathrm{succ}(\mathrm{pred}(z)) = z$ và $\mathrm{pred}(\mathrm{succ}(z)) = z$ với một biến $z$ |
| Kiểu đồng nhất | J trên $\mathrm{refl}$ | các luật grupoit ở ngoài trường hợp $\mathrm{refl}$ |
| Các vũ trụ $\mathcal{U}_0 : \mathcal{U}_1 : \cdots$ | viết không có ánh xạ giải mã, tích lũy | $\mathrm{ua}$, theo tiên đề |
| Đường tròn | hàm khử trên $\mathrm{base}$ | hàm khử trên $\mathrm{loop}$ |
| Đối tích thớ đồng luân | hàm khử trên $\mathrm{inl}$ và $\mathrm{inr}$ | hàm khử trên $\mathrm{glue}$ |
| Phép $n$-chặt cụt, $n \ge -1$ | hàm khử trên $\lvert a \rvert_n$ | hạng thức nói rằng $\lVert A \rVert_n$ là một $n$-kiểu |

Ta đọc bảng theo từng dòng. Với mỗi phần, ta nêu quy tắc hình thành, các hàm tạo, dữ liệu của hàm khử, những họ mà hàm khử đi vào được, và các quy tắc tính của nó. Vũ trụ của mỗi kiểu trong các mục từ @sec:mltt-pi-sigma đến @sec:mltt-identity được cho bởi danh sách trong @sec:mltt-universes.

**Hàm phụ thuộc.** Với $A : \mathcal{U}_i$ và $B : A \to \mathcal{U}_i$, kiểu $\Pi(x : A)\, B(x)$ nằm trong $\mathcal{U}_i$. Các phần tử của nó được tạo ra bằng $\lambda$ và được dùng bằng phép áp dụng. Các quy tắc $\beta$ và $\eta$ của @eq:mltt-beta-eta là phán đoán. Cho $f, g : \Pi(x : A)\, B(x)$ cùng với một đường $f(x) = g(x)$ với mỗi $x : A$. Chương 2 gọi một họ đường như thế là một đồng luân. Không quy tắc nào của mục này biến một đồng luân thành một đường $f = g$. Nguyên lý làm được điều đó là tính ngoại diên của hàm, mà F7 đã bàn đến trong Mục 11.5 của nó. Trong cuốn sách này, nguyên lý đó là một định lý của Chương 4, được chứng minh từ tiên đề.

**Cặp phụ thuộc.** Với cùng $A$ và $B$ đó, kiểu $\Sigma(x : A)\, B(x)$ nằm trong $\mathcal{U}_i$, và hàm tạo của nó tạo ra các cặp $(a, b)$. Hàm khử đi vào được mỗi họ $C$ trên kiểu Σ, với giá trị trong một vũ trụ bất kỳ. Dữ liệu của nó là một phần tử $g(a, b) : C((a, b))$ với mỗi cặp. Các quy tắc $\mathrm{pr}_1((a, b)) \equiv a$ và $\mathrm{pr}_2((a, b)) \equiv b$ là phán đoán, và quy tắc @eq:mltt-sigma-rule của hàm khử cũng vậy. Với một biến $w$, đẳng thức $w = (\mathrm{pr}_1(w), \mathrm{pr}_2(w))$ là một đường, do @prop:mltt-sigma-eta đưa ra. Cuốn sách năm 2013 cũng chọn như vậy [@hottbook2013, Chapter 1, Notes].

**Kiểu quy nạp.** Các kiểu $\mathbf{0}$, $\mathbf{1}$, $\mathbf{2}$, $\mathbb{N}$ và $\mathbb{Z}$ nằm trong $\mathcal{U}_0$, và $A + B$ nằm trong $\mathcal{U}_i$ khi cả $A$ và $B$ nằm trong đó. Các hàm tạo của chúng là các hàm tạo trong @sec:mltt-data. Mỗi hàm khử đi vào được mỗi họ $C$ trên kiểu của nó, với giá trị trong một vũ trụ bất kỳ, và dữ liệu của nó là một trường hợp cho mỗi hàm tạo. Trên mỗi hàm tạo, nó tính được theo phán đoán, như trong @eq:mltt-nat-rules. Tính duy nhất của nó là một đường, tại mỗi điểm: hai hàm thỏa mãn cùng các đẳng thức thì trùng nhau tại mỗi $n$, theo @prop:mltt-nat-unique. Để hai hàm đó bằng nhau như các hàm, ta cần thêm tính ngoại diên của hàm. Vì vậy $n + 0 \equiv n$ là một phán đoán, còn $0 + n = n$ là một đường (@ex:mltt-zero-plus).

**Các số nguyên.** Các số nguyên có ba hàm tạo của @def:mltt-integers. Các hàm $\mathrm{succ}$ và $\mathrm{pred}$ tính được trên mỗi số nguyên đóng, chẳng hạn $\mathrm{neg}(3)$. Với một biến $z$, hạng thức $\mathrm{succ}(\mathrm{pred}(z))$ bị kẹt, vì ta không biết $z$ thuộc trường hợp nào. Đường tới $z$ có được nhờ @prop:mltt-int-successor.

**Kiểu đồng nhất.** Với $A : \mathcal{U}_i$ và $a, b : A$, kiểu $a =_A b$ nằm trong $\mathcal{U}_i$, và hàm tạo của nó cho $\mathrm{refl}_a : a = a$. Động cơ $C$ của J là một họ trên mọi $x, y : A$ và $p : x = y$, với giá trị trong một vũ trụ bất kỳ. Dữ liệu của J là một phần tử $c(x) : C(x, x, \mathrm{refl}_x)$ với mỗi $x : A$. Quy nạp đường có gốc là một định lý, không phải một quy tắc (@thm:mltt-based-induction). Quy tắc @eq:mltt-j-rule của J trên $\mathrm{refl}$ là một phán đoán. F7 đã dựng các phép toán grupoit bằng J và chứng minh các luật của chúng (@thm:idty-groupoid). Một luật chỉ đúng theo phán đoán ở chỗ J gặp $\mathrm{refl}$. Chẳng hạn, F7 đã chọn phép nối $\mathrm{trans}$ với $\mathrm{trans}(p, \mathrm{refl}_y) \equiv p$ (@prop:idty-trans). Luật $\mathrm{trans}(\mathrm{refl}_x, q) = q$ với một biến $q$ là một đường. Chương 2 viết các phép toán này bằng ký hiệu của cuốn sách.

**Vũ trụ.** Một phần tử $A : \mathcal{U}_i$ tự nó đã là một kiểu, không có ánh xạ giải mã nào ở giữa (@sec:mltt-universes). Mỗi vũ trụ nằm trong vũ trụ tiếp theo, và mỗi kiểu của $\mathcal{U}_i$ là một kiểu của $\mathcal{U}_{i+1}$. Với mỗi tương đương $e$ giữa hai kiểu của $\mathcal{U}_i$, tiên đề cho một đường $\mathrm{ua}(e)$ trong $\mathcal{U}_i$. Không quy tắc nào tính với $\mathrm{ua}$. Một vũ trụ không có hàm khử: không quy tắc nào định nghĩa một hàm trên $\mathcal{U}_i$ bằng cách xét các trường hợp của các kiểu trong nó.

**Đường tròn.** Đường tròn $S^1$ là một kiểu của $\mathcal{U}_0$, với hàm tạo điểm $\mathrm{base} : S^1$ và hàm tạo đường $\mathrm{loop} : \mathrm{base} = \mathrm{base}$. Chương 6 nghiên cứu nó. Cho $P$ là một họ trên đường tròn, với giá trị trong một vũ trụ bất kỳ. Hàm khử nhận một điểm $b : P(\mathrm{base})$ và một đường $\ell : \mathrm{transport}^P(\mathrm{loop}, b) = b$, và cho một hàm $\Pi(x : S^1)\, P(x)$. Hàm này đưa $\mathrm{base}$ tới $b$ theo phán đoán, còn nó chỉ đưa $\mathrm{loop}$ tới $\ell$ sai khác một đường. Với một họ hằng, dữ liệu là một điểm và một vòng tại điểm đó.

**Đối tích thớ đồng luân.** Cho $A, B, C : \mathcal{U}_i$, cùng các ánh xạ $f : C \to A$ và $g : C \to B$. Đối tích thớ đồng luân của span $A \leftarrow C \to B$ là một kiểu của $\mathcal{U}_i$. Nó có hai hàm tạo điểm $\mathrm{inl}$ và $\mathrm{inr}$, và một đường $\mathrm{glue}(c) : \mathrm{inl}(f(c)) = \mathrm{inr}(g(c))$ với mỗi $c : C$. Cho $P$ là một họ trên đối tích thớ đồng luân, với giá trị trong một vũ trụ bất kỳ. Hàm khử nhận $h : \Pi(a : A)\, P(\mathrm{inl}(a))$, $k : \Pi(b : B)\, P(\mathrm{inr}(b))$ và, với mỗi $c : C$, một đường $\mathrm{transport}^P(\mathrm{glue}(c), h(f(c))) = k(g(c))$. Nó cho một phần tử của $P(x)$ với mỗi $x$ trong đối tích thớ đồng luân. Trên $\mathrm{inl}(a)$ và $\mathrm{inr}(b)$, hàm khử tính được theo phán đoán, còn trên $\mathrm{glue}(c)$ nó chỉ tính được sai khác một đường.

**Phép chặt cụt.** Hằng số $n$ của một phép chặt cụt là một số với $n \ge -1$, và Chương 5 định nghĩa các $n$-kiểu: một $(-1)$-kiểu là một mệnh đề thuần (mere proposition), và một $0$-kiểu là một tập hợp. Với $A : \mathcal{U}_i$, phép $n$-chặt cụt (n-truncation) của $A$ là một kiểu $\lVert A \rVert_n$ của $\mathcal{U}_i$. Nó có một điểm $\lvert a \rvert_n$ với mỗi $a : A$, và một hàm tạo nói rằng $\lVert A \rVert_n$ là một $n$-kiểu. Hàm khử chỉ đi vào được những họ $P$ mà mọi kiểu $P(x)$ đều là $n$-kiểu, với giá trị trong một vũ trụ bất kỳ. Một chứng minh rằng mỗi $P(x)$ là một $n$-kiểu là một phần trong dữ liệu của nó. Hàm khử còn nhận một phần tử của $P(\lvert a \rvert_n)$ với mỗi $a : A$. Hạn chế này là cần thiết. Với $n = -1$, một hàm khử vào họ hằng $\mathbf{2}$ sẽ đưa $\lvert b \rvert_{-1}$ tới $b$, trong khi hai điểm $\lvert 0_{\mathbf{2}} \rvert_{-1}$ và $\lvert 1_{\mathbf{2}} \rvert_{-1}$ của một mệnh đề thuần thì bằng nhau. Khi đó ta sẽ được $0_{\mathbf{2}} = 1_{\mathbf{2}}$, trái với @prop:mltt-true-false. Trên $\lvert a \rvert_n$, hàm khử tính được theo phán đoán. Hàm tạo thuộc loại thứ hai cho các đường, và trên các đường đó hàm khử chỉ tính được sai khác một đường, giống như với $\mathrm{loop}$ và $\mathrm{glue}$.

## Tiên đề, các lược đồ quy tắc và những gì không được giả thiết

Các quy tắc trong các mục từ @sec:mltt-judgements đến @sec:mltt-identity và bảng trên, đọc như vừa rồi, là toàn bộ các quy tắc. Năm điều nữa làm cho phát biểu của lý thuyết được đầy đủ.

- **Tiên đề.** Có một tiên đề duy nhất: tính đơn trị, cho mỗi vũ trụ $\mathcal{U}_i$. Nó phát biểu rằng ánh xạ từ các đường $A = B$ trong $\mathcal{U}_i$ tới các tương đương giữa $A$ và $B$ là một tương đương (@def:idty-univalence). Nghịch đảo của ánh xạ này là $\mathrm{ua}$. Cuốn sách dùng tiên đề này từ Chương 4 trở đi.
- **Tính ngoại diên của hàm là một định lý.** Mục 4.4 chứng minh nó từ tính đơn trị, cho các hàm giữa các kiểu của những vũ trụ bất kỳ. F7 đã phát biểu phép suy ra này mà không chứng minh (@thm:idty-ua-funext). Các Chương 1 đến 3 chỉ dùng tính ngoại diên của hàm như một giả thiết được nêu tên.
- **Lược đồ quy tắc.** Ba lược đồ quy tắc cho các kiểu quy nạp bậc cao được dùng từ Chương 6 trở đi: đường tròn, đối tích thớ đồng luân của một span, và phép $n$-chặt cụt. Mỗi lược đồ cho một kiểu trong cùng vũ trụ với dữ liệu của nó. Các phép treo, các mặt cầu, các phép nối, các tổng nêm, các đối thớ và các bộ đối cân bằng đều là đối tích thớ đồng luân, và thương tập hợp là phép $0$-chặt cụt của một bộ đối cân bằng. Vì vậy cuốn sách không cần một lý thuyết tổng quát về các kiểu quy nạp bậc cao. Các quy tắc tính trên hàm tạo điểm đúng theo phán đoán, còn các quy tắc tính trên hàm tạo đường chỉ đúng nhờ một đường, như trong cuốn sách năm 2013 [@hottbook2013, Chapter 6].
- **Không giả thiết.** Luật bài trung, tiên đề chọn và phép hạ bậc vũ trụ cho mệnh đề (propositional resizing) không bao giờ được lặng lẽ sử dụng. Ở chỗ nào một trong ba điều đó là cần thiết, nó là một giả thiết nằm trong phát biểu. Dạng không hạn chế của luật phủ định kép và của tiên đề chọn, phát biểu cho mọi kiểu, mâu thuẫn với tính đơn trị. Các Mục 5.8 và 7.2 chứng minh điều này.
- **Tính phi mâu thuẫn.** Các mô hình đã công bố bao quát một số phần của lý thuyết. Kapulkin và Lumsdaine đã viết ra mô hình của Voevodsky trong các phức Kan, tức là các tập đơn hình thuộc một loại đặc biệt. Mô hình có một vũ trụ đơn trị, và họ dự đoán rằng phương pháp này cũng cho một tháp vũ trụ [@kapulkin2021]. Lumsdaine và Shulman dựng các mô hình của những kiểu quy nạp bậc cao, trong đó có các mặt cầu, các đối tích thớ đồng luân và các phép chặt cụt, trong những phạm trù mô hình thích hợp, kể cả phạm trù các tập đơn hình [@lumsdaineshulman2020]. Lý thuyết kiểu của họ không có vũ trụ, và phương pháp của họ không chỉ ra rằng một vũ trụ đóng dưới các kiểu này. Cuốn sách này giả thiết tính đóng đó trong các lược đồ quy tắc của nó. Ta dẫn các kết quả này. Không chứng minh nào của cuốn sách dùng chúng.

Một định lý của một chương sau có thể cần nhiều hơn những điều này. Khi đó phát biểu của nó nêu tên giả thiết, như điểm “Không giả thiết” đòi hỏi. Mỗi chứng minh của cuốn sách nói rõ nó dùng gì trong số tiên đề và các lược đồ quy tắc. Cho đến hết Chương 3, không chứng minh nào dùng tiên đề hay lược đồ nào.

## Một chứng minh không dùng tiên đề là một chương trình

Một tiên đề là một hằng có một kiểu, không kèm quy tắc tính nào. Một lược đồ quy tắc cho một kiểu quy nạp bậc cao thêm các hàm tạo đường, mà chúng cũng không tính được. Các quy tắc không có những thứ đó có một tính chất của phép tính mà F7 gọi là [[canonicity|tính chính tắc]] (@def:tstr-canonicity). Mỗi hạng thức đóng của $\mathbb{N}$ được tính thành một số hạng số $\mathrm{succ}(\cdots \mathrm{succ}(0))$. Cuốn sách năm 2013 chứng minh điều này cho các quy tắc của nó, không có tính đơn trị và không có các kiểu quy nạp bậc cao [@hottbook2013, Section A.4]. F7 đã chứng minh nó cho hệ hình thức ở Chương 9 của F7 (@thm:tstr-canonicity).

Vì vậy một chứng minh không dùng tiên đề và lược đồ nào là một chương trình chạy được. Một hạng thức đóng $f : \mathbb{N} \to \mathbb{N}$ thuộc loại này tính được các giá trị của nó, và một chứng minh đóng của $\Sigma(n : \mathbb{N})\, P(n)$ tính ra một số hạng số $n$ cùng một chứng minh của $P(n)$. Mọi chứng minh của chương này đều thuộc loại đó.

Một tiên đề làm phép tính dừng lại. Cho $X$ là một biến của vũ trụ. Họ $\lambda X.\, X$ trên $\mathcal{U}_0$ cho một phép vận chuyển dọc theo $\mathrm{ua}(e)$, với $e$ là phép đổi chỗ của $\mathbf{2}$. Hạng thức $\mathrm{transport}^{\lambda X.\, X}(\mathrm{ua}(e), 0_{\mathbf{2}})$ là một hạng thức đóng của $\mathbf{2}$. J chỉ tính được trên $\mathrm{refl}$, mà $\mathrm{ua}(e)$ không phải là $\mathrm{refl}$, nên không quy tắc nào áp dụng được. Hạng thức này không bằng $0_{\mathbf{2}}$ và cũng không bằng $1_{\mathbf{2}}$ theo phán đoán. Chương 4 chứng minh rằng nó bằng $1_{\mathbf{2}}$ sai khác một đường. Cuốn sách năm 2013 để ngỏ câu hỏi liệu có thể làm cho những hằng như thế tính được, và nhờ đó lấy lại tính chính tắc, hay không [@hottbook2013, Section A.4].

Lý thuyết kiểu lập phương đưa ra một dạng câu trả lời. Trong lý thuyết đó, một đường là một ánh xạ từ một đoạn trừu tượng, tính đơn trị và tính ngoại diên của hàm là các định lý, và phép vận chuyển tính được [@cohen2018]. Mục 4.9 mô tả nó bằng lời. Cuốn sách này giữ các quy tắc của cuốn sách năm 2013.

::: check chk:mltt-axioms

1. Với mỗi đẳng thức sau, hãy cho biết nó đúng theo phán đoán hay chỉ đúng nhờ một đường: $\mathrm{pr}_1((a, b))$ và $a$; $w$ và $(\mathrm{pr}_1(w), \mathrm{pr}_2(w))$ với một biến $w$; $\mathrm{succ}(\mathrm{pred}(\mathrm{neg}(3)))$ và $\mathrm{neg}(3)$; $\lambda x.\, f(x)$ và $f$.
2. Một chứng minh trong Chương 2 cần $f = g$ từ một đường $f(x) = g(x)$ với mỗi $x$. Phát biểu của nó phải chứa điều gì?
3. Vì sao hạng thức đóng $\mathrm{transport}^{\lambda X.\, X}(\mathrm{ua}(e), 0_{\mathbf{2}})$ không phải là một phản ví dụ cho tính phi mâu thuẫn của lý thuyết, dù nó không được tính thành hàm tạo nào?
:::
