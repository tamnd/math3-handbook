---
title: Khi nào liên hợp trái tồn tại?
source: content/F6-category-theory/07-adjoint-functor-theorems/01-aft-question.md
source_hash: "606042d2"
translator: agent
reviewed_by: ""
---

Một liên hợp phải bảo toàn giới hạn (@thm:adj-preserves-limits). Mục này nêu hai hàm tử bảo toàn mọi giới hạn nhưng không có liên hợp trái. Trong cả hai, vật cản là cỡ. Sau đó mục này chuyển câu hỏi thành một câu hỏi về vật đầu.

## Các số thứ tự

Các số thứ tự tạo thành một phạm trù $\mathsf{Ord}$, một tiền thứ tự với một cấu xạ $\alpha \to \beta$ khi $\alpha \le \beta$. Đây là @def:cat-preorder trên một lớp thay cho một tập. Các vật của nó tạo thành một lớp thực sự, nhưng mỗi tập hom có nhiều nhất một phần tử, nên $\mathsf{Ord}$ là nhỏ địa phương. Trong phạm trù đối $\mathsf{Ord}^{\mathrm{op}}$, có một cấu xạ $\alpha \to \beta$ khi $\beta \le \alpha$.

Một nón trên một biểu đồ trong một tiền thứ tự là một vật nằm dưới mọi vật của biểu đồ, vì mọi tam giác của nó đều giao hoán. Vậy một giới hạn trong một tiền thứ tự là một cận dưới lớn nhất của các vật của biểu đồ. Trong $\mathsf{Ord}^{\mathrm{op}}$, một cận dưới lớn nhất là một cận trên nhỏ nhất trong $\mathsf{Ord}$. Mỗi tập $S$ các số thứ tự có cận trên nhỏ nhất $\bigcup S$, là một số thứ tự. Vậy $\mathsf{Ord}^{\mathrm{op}}$ là đầy đủ. Sơ đồ rỗng có giới hạn $0$, vật cuối của $\mathsf{Ord}^{\mathrm{op}}$.

Cho $\mathbf{1}$ là phạm trù có một vật $\ast$ và một cấu xạ, và cho $G \colon \mathsf{Ord}^{\mathrm{op}} \to \mathbf{1}$ là hàm tử duy nhất. Mỗi nón trong $\mathbf{1}$ là một nón giới hạn, vì giữa hai vật bất kỳ có đúng một cấu xạ. Vậy $G$ bảo toàn mọi giới hạn.

Một liên hợp trái $F$ của $G$ sẽ cho một song ánh $\mathsf{Ord}^{\mathrm{op}}(F(\ast), \alpha) \cong \mathbf{1}(\ast, \ast)$ với mỗi số thứ tự $\alpha$. Vậy $F(\ast)$ sẽ có đúng một cấu xạ đến mỗi vật, và nó sẽ là một vật đầu của $\mathsf{Ord}^{\mathrm{op}}$. Đó là một số thứ tự $\gamma$ với $\alpha \le \gamma$ với mọi số thứ tự $\alpha$. Không có $\gamma$ nào như vậy, vì $\gamma < \gamma + 1$. Đây là lập luận của Burali-Forti (@thm:wo-burali-forti). Vậy $G$ không có liên hợp trái. @fig:aft-question cho thấy các phần cắt hữu hạn, mỗi phần cắt đều có một vật đầu.

Khó khăn là $\mathsf{Ord}^{\mathrm{op}}$ có giới hạn của mọi biểu đồ được đánh chỉ số bởi các tập, nhưng vật đầu sẽ là giới hạn của biểu đồ gồm mọi vật, một lớp thực sự. Các định lý hàm tử liên hợp thêm một điều kiện để đưa một giới hạn như vậy về một giới hạn trên một tập.

## Đại số Boole đầy đủ

Một đại số Boole đầy đủ là một đại số Boole trong đó mỗi tập con có một cận trên nhỏ nhất và một cận dưới lớn nhất. Một đồng cấu đầy đủ là một đồng cấu đại số Boole bảo toàn mọi cận trên nhỏ nhất và mọi cận dưới lớn nhất. Chúng tạo thành một phạm trù $\mathsf{CBA}$, với một hàm tử quên $U \colon \mathsf{CBA} \to \mathsf{Set}$.

Phạm trù $\mathsf{CBA}$ là đầy đủ, và $U$ bảo toàn giới hạn. Tích của một họ các đại số Boole đầy đủ là tập tích với các phép toán lấy theo từng tọa độ. Bộ cân bằng của hai đồng cấu đầy đủ $f, g \colon A \to B$ là tập $\{ a \in A : f(a) = g(a) \}$. Nó đóng với phép lấy phần bù và với mọi cận trên nhỏ nhất và cận dưới lớn nhất, vì $f$ và $g$ bảo toàn chúng. Vậy nó là một đại số Boole đầy đủ, và phép bao hàm là bộ cân bằng trong $\mathsf{CBA}$. Theo @thm:lim-products-equalizers, mọi giới hạn đều tồn tại, và $U$ bảo toàn chúng, vì nó bảo toàn tích và bộ cân bằng.

Một đại số con đầy đủ của $A$ là một tập con đóng với phép lấy phần bù và với mọi cận trên nhỏ nhất và cận dưới lớn nhất trong $A$. Giao của các đại số con đầy đủ là một đại số con đầy đủ, nên mỗi tập con $T$ của $A$ nằm trong một đại số con đầy đủ nhỏ nhất, đại số con đầy đủ sinh bởi $T$. Định lý sau được Gaifman và Hales chứng minh độc lập vào năm 1964 [@gaifman1964; @hales1964]. Chứng minh của nó dài, và ta không trình bày.

::: theorem thm:aft-gaifman-hales (Gaifman và Hales) {lean="none: Mathlib không có đại số Boole đầy đủ tự do và không có định lý Gaifman và Hales"}
Với mỗi bản số $\kappa$, có một đại số Boole đầy đủ $B$ có nhiều hơn $\kappa$ phần tử và được sinh, như một đại số Boole đầy đủ, bởi một tập đếm được.
:::

Vậy $U$ không có liên hợp trái. Giả sử $F \dashv U$, và cho $\eta \colon \mathbb{N} \to U(F(\mathbb{N}))$ là đơn vị tại $\mathbb{N}$. Cho $\kappa = |F(\mathbb{N})|$, và cho $B$ như trong @thm:aft-gaifman-hales, được sinh bởi $b_0, b_1, \dots$. Ánh xạ $n \mapsto b_n$ bằng $U(h) \circ \eta$ với một đồng cấu đầy đủ $h \colon F(\mathbb{N}) \to B$. Ảnh của $h$ là một đại số con đầy đủ của $B$, vì $h$ bảo toàn phần bù và mọi cận trên nhỏ nhất và cận dưới lớn nhất. Nó chứa mỗi $b_n$, nên nó là toàn bộ $B$. Khi đó $|B| \le \kappa$, mâu thuẫn.

Với các số thứ tự, vật bị thiếu là một số thứ tự lớn nhất. Ở đây khó khăn khác: các đại số sinh bởi một tập đếm được không có cận nào về cỡ. Một vật tự do trên $\mathbb{N}$ sẽ phải có một ánh xạ toàn ánh lên mỗi đại số đó.

## Liên hợp trái như vật đầu

Các ví dụ gợi ý nơi cần tìm. Theo @thm:adj-universal-arrows, một hàm tử $G \colon \mathcal{D} \to \mathcal{C}$ có liên hợp trái khi và chỉ khi mỗi vật $X$ của $\mathcal{C}$ có một mũi tên phổ dụng $(A, \eta)$ đến $G$. Theo @def:adj-universal-arrow, đó là một cấu xạ $\eta \colon X \to G(A)$ mà mỗi $f \colon X \to G(Y)$ phân tích qua nó theo đúng một cách. Vậy một mũi tên phổ dụng là một vật đầu của một phạm trù có các vật là các cấu xạ $X \to G(Y)$. @sec:aft-general gọi phạm trù này là phạm trù dấu phẩy của $X$ trên $G$.

Vậy câu hỏi trở thành: khi nào một phạm trù có vật đầu? Một vật đầu là giới hạn của hàm tử đồng nhất của phạm trù (@exr:aft-initial-limit). Khi phạm trù đầy đủ và nhỏ, giới hạn này tồn tại. Nhưng @sec:aft-initial chỉ ra rằng một phạm trù nhỏ đầy đủ là một tiền thứ tự, nên trường hợp này hiếm. Điều kiện hữu ích là một tập các vật làm được việc của mọi vật. Trong $\mathsf{Ord}^{\mathrm{op}}$ và trong $\mathsf{CBA}$, không có tập nào như vậy.

::: check chk:aft-question
1. Cho $S = \{2, 5, \omega\}$, xem như một biểu đồ trong $\mathsf{Ord}^{\mathrm{op}}$ không có cấu xạ nào ngoài các cấu xạ đồng nhất. Giới hạn của $S$ là gì, và các cạnh của nó là gì?
2. Trong phần cắt $\{0, 1, \dots, n\}$ của $\mathsf{Ord}^{\mathrm{op}}$, vật nào là vật đầu, và vật nào là vật cuối?
3. Cho $f \colon A \to B$ là một đồng cấu đầy đủ giữa các đại số Boole đầy đủ. Vì sao ảnh của $f$ đóng với mọi cận trên nhỏ nhất trong $B$?
:::
