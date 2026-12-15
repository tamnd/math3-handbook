---
title: Các luật của đại số tập hợp
source: content/F1-proofs/04-sets/04-set-algebra.md
source_hash: "67a8f449"
translator: agent
reviewed_by: ""
---

Các số tuân theo những luật như $a + b = b + a$ và $a(b + c) = ab + ac$. Các tập hợp tuân theo những luật cùng loại cho $\cup$, $\cap$ và phần bù. Mỗi luật của tập hợp đến từ một luật của logic, vì $\cup$ được xây trên “hoặc”, $\cap$ trên “và”, còn phần bù trên “không”. Phương pháp chứng minh là đuổi theo phần tử, cùng với @prop:extensionality.

::: proposition prop:sets-basic-laws (Các luật đầu tiên của hợp và giao)
Cho $A$, $B$ và $C$ là các tập hợp. Khi đó:

1. $A \cup B = B \cup A$ và $A \cap B = B \cap A$;
2. $(A \cup B) \cup C = A \cup (B \cup C)$ và $(A \cap B) \cap C = A \cap (B \cap C)$;
3. $A \cup A = A$ và $A \cap A = A$;
4. $A \cup \varnothing = A$ và $A \cap \varnothing = \varnothing$;
5. $A \cap B \subseteq A \subseteq A \cup B$.
:::

::: proof
Ta chứng minh luật thứ nhất của phần 2. Các luật còn lại suy ra theo cùng cách từ các luật tương ứng của logic. Với mỗi $x$,
$$ x \in (A \cup B) \cup C \iff (x \in A \text{ hoặc } x \in B) \text{ hoặc } x \in C \iff x \in A \text{ hoặc } (x \in B \text{ hoặc } x \in C) \iff x \in A \cup (B \cup C) . $$
Bước đầu tiên và bước cuối cùng là định nghĩa của hợp, được dùng hai lần. Bước ở giữa là luật $(P \lor Q) \lor R \iff P \lor (Q \lor R)$ của Chương 1. Vậy hai tập hợp có cùng các phần tử, và chúng bằng nhau.
:::

Chứng minh này là một chuỗi các phép tương đương, và nó chứng minh cả hai bao hàm cùng một lúc. Một chuỗi như vậy là chứng minh ngắn nhất khi mỗi bước là một luật của logic. Khi một bước cần suy nghĩ nhiều hơn, hai bao hàm riêng rẽ sẽ rõ ràng hơn. Chứng minh tiếp theo cho thấy cả hai cách viết.

::: proposition prop:distributive-sets (Các luật phân phối)
Cho $A$, $B$ và $C$ là các tập hợp. Khi đó
$$ A \cap (B \cup C) = (A \cap B) \cup (A \cap C) \quad\text{và}\quad A \cup (B \cap C) = (A \cup B) \cap (A \cup C) . $$
:::

::: proof
Ta chứng minh luật thứ nhất bằng hai bao hàm.

Lấy $x \in A \cap (B \cup C)$. Khi đó $x \in A$, và $x \in B$ hoặc $x \in C$. Ta xét hai trường hợp. Nếu $x \in B$, thì $x \in A$ và $x \in B$, nên $x \in A \cap B$. Nếu $x \in C$, thì tương tự $x \in A \cap C$. Trong cả hai trường hợp, $x \in (A \cap B) \cup (A \cap C)$.

Bây giờ lấy $x \in (A \cap B) \cup (A \cap C)$. Khi đó $x \in A \cap B$ hoặc $x \in A \cap C$. Trong trường hợp thứ nhất, $x \in A$ và $x \in B$. Khi đó $x \in B \cup C$, nên $x \in A \cap (B \cup C)$. Trường hợp thứ hai giống hệt, với $C$ thay cho $B$. Vậy hai tập hợp bằng nhau.

Với luật thứ hai, ta dùng một chuỗi. Với mỗi $x$,
$$ x \in A \cup (B \cap C) \iff P \lor (Q \land R) \iff (P \lor Q) \land (P \lor R) \iff x \in (A \cup B) \cap (A \cup C), $$
trong đó $P$, $Q$ và $R$ là các mệnh đề $x \in A$, $x \in B$ và $x \in C$. Bước ở giữa là luật phân phối của “hoặc” đối với “và” ở Chương 1.
:::

Chứng minh bằng hai bao hàm đã dùng một phép chứng minh theo từng trường hợp: “$x \in B$ hoặc $x \in C$” tách lập luận thành hai phần. Phần lớn các chứng minh về hợp cần chia trường hợp theo cách này.

Một biểu đồ Venn giúp bạn đoán một luật và kiểm tra nó. Trong @fig:venn-three, $B \cup C$ là tập các miền từ 2 đến 7, nên $A \cap (B \cup C)$ gồm các miền 4, 5 và 7. Ở vế phải, $A \cap B$ gồm các miền 4 và 7, còn $A \cap C$ gồm các miền 5 và 7, nên hợp của chúng gồm các miền 4, 5 và 7. Hai vế khớp nhau. Phép kiểm tra này thật ra là một chứng minh, vì tám miền phủ hết cả tám khả năng thuộc hay không thuộc. Nó hoạt động giống như một bảng chân trị có tám dòng. Với bốn tập hợp trở lên, các hình tròn không thể thể hiện hết mọi khả năng, và khi đó logic của chứng minh ở trên an toàn hơn một hình vẽ.

## Các luật De Morgan

Chương 1 đã chỉ ra rằng “không ($P$ hoặc $Q$)” nghĩa là “(không $P$) và (không $Q$)”, và “không ($P$ và $Q$)” nghĩa là “(không $P$) hoặc (không $Q$)”. Đó là các luật De Morgan cho mệnh đề. Với tập hợp, chúng cho biết phần bù tác động thế nào lên hợp và giao.

::: theorem thm:de-morgan-sets (Các luật De Morgan cho tập hợp)
Cho $A$ và $B$ là các tập con của một tập vũ trụ $U$. Khi đó
$$ (A \cup B)^{c} = A^{c} \cap B^{c} \quad\text{và}\quad (A \cap B)^{c} = A^{c} \cup B^{c} . $$
:::

::: proof
Với mỗi $x \in U$,
$$ x \in (A \cup B)^{c} \iff \text{không } (x \in A \text{ hoặc } x \in B) \iff x \notin A \text{ và } x \notin B \iff x \in A^{c} \cap B^{c} . $$
Bước ở giữa là luật De Morgan cho mệnh đề. Luật thứ hai có cùng chứng minh, với “và” và “hoặc” đổi chỗ cho nhau.
:::

::: lean thm:de-morgan-sets
:::

@fig:de-morgan-sets minh họa luật thứ nhất. Nói bằng lời: một phần tử nằm ngoài hợp khi nó nằm ngoài cả hai tập. Cùng chứng minh đó cho các luật với một tập $C$ bất kỳ thay cho $U$, chẳng hạn $C \setminus (A \cup B) = (C \setminus A) \cap (C \setminus B)$.

::: figure fig:de-morgan-sets {fig=f1-de-morgan-sets width=1.0}
Luật De Morgan $(A \cup B)^{c} = A^{c} \cap B^{c}$. (a) Hợp của $A$ và $B$. (b) Phần bù của nó trong $U$. (c) Phần bù của $A$ và phần bù của $B$, mỗi phần được tô một màu nhạt. Hai màu nhạt chồng lên nhau ở miền tô đậm, đó chính là miền của (b).
:::

## Các luật về bao hàm

Một số tính chất của tập hợp là những mệnh đề về bao hàm. Sau đây là một tính chất hữu ích.

::: proposition prop:sets-subset-intersection (Bao hàm và giao)
Với các tập hợp $A$ và $B$, $A \subseteq B$ khi và chỉ khi $A \cap B = A$.
:::

::: proof
Giả sử $A \subseteq B$. Theo phần 5 của @prop:sets-basic-laws, $A \cap B \subseteq A$. Với bao hàm còn lại, lấy $x \in A$. Khi đó $x \in B$, vì $A \subseteq B$, nên $x \in A \cap B$. Do đó $A \cap B = A$.

Ngược lại, giả sử $A \cap B = A$, và lấy $x \in A$. Khi đó $x \in A \cap B$, nên $x \in B$. Do đó $A \subseteq B$.
:::

Tính chất tương tự cũng đúng với hợp: $A \subseteq B$ khi và chỉ khi $A \cup B = B$. Bạn sẽ chứng minh điều này ở @exr:sets-union-subset.

## Một luật sai

Không phải công thức nào trông có vẻ đúng cũng là một luật. Có phải $(A \cup B) \setminus B = A$ với mọi tập hợp không? Hãy thử $A = B = \{1\}$. Vế trái là $\{1\} \setminus \{1\} = \varnothing$, còn vế phải là $\{1\}$. Vậy công thức này sai, và một phản ví dụ là đủ để chứng minh điều đó. Luật đúng là $(A \cup B) \setminus B = A \setminus B$: bỏ $B$ đi thì cũng bỏ đi phần của $A$ nằm trong $B$. Một biểu đồ Venn cho thấy ngay những lỗi như vậy, và vẽ một biểu đồ trước khi thử chứng minh một luật là một thói quen tốt.

::: check chk:sets-laws
1. Dùng các miền của @fig:venn-three để kiểm tra $A \cup (B \cap C) = (A \cup B) \cap (A \cup C)$.
2. Chứng minh $A \setminus B = A \cap B^{c}$ với các tập con $A$ và $B$ của $U$, bằng một chuỗi các phép tương đương.
3. Có phải $A \setminus (B \setminus C) = (A \setminus B) \setminus C$ với mọi tập hợp không? Hãy thử $A = B = C = \{1\}$.
:::
