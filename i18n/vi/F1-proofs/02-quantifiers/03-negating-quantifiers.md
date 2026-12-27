---
title: Phủ định các mệnh đề có lượng từ
source: content/F1-proofs/02-quantifiers/03-negating-quantifiers.md
source_hash: "abe50b58"
translator: agent
reviewed_by: ""
---

Một thầy giáo nói: “Mọi học sinh đều qua bài kiểm tra.” Bạn biết điều này không đúng. Vậy bạn biết gì? Không phải là mọi học sinh đều trượt. Bạn chỉ biết rằng có ít nhất một học sinh không qua. Phủ định của “mọi học sinh đều qua” là “có một học sinh không qua”. Tương tự, phủ định của “có một học sinh được điểm tối đa” không phải là “có một học sinh không được điểm tối đa”. Nó là “không học sinh nào được điểm tối đa”, nghĩa là “mọi học sinh đều được ít hơn điểm tối đa”.

Vậy một chữ “không” đặt trước một lượng từ đổi “với mọi” thành “tồn tại” và “tồn tại” thành “với mọi”, rồi đi vào trong tới vị từ. Sau đây là quy tắc này bằng ký hiệu.

::: proposition prop:negate-forall (Phủ định của “với mọi”)
Cho $P(x)$ là một vị từ trên một miền $D$. Khi đó $\neg \, \forall x \, P(x)$ và $\exists x \, \neg P(x)$ có cùng giá trị chân lý.
:::

::: proof
Mệnh đề $\forall x \, P(x)$ sai khi và chỉ khi $P(a)$ sai với ít nhất một đối tượng $a$ của $D$. Điều đó xảy ra khi và chỉ khi $\neg P(a)$ đúng với ít nhất một $a$, và đó là nghĩa của $\exists x \, \neg P(x)$.
:::

::: lean prop:negate-forall
:::

::: proposition prop:negate-exists (Phủ định của “tồn tại”)
Cho $P(x)$ là một vị từ trên một miền $D$. Khi đó $\neg \, \exists x \, P(x)$ và $\forall x \, \neg P(x)$ có cùng giá trị chân lý.
:::

::: proof
Mệnh đề $\exists x \, P(x)$ sai khi và chỉ khi không có đối tượng $a$ nào của $D$ mà $P(a)$ đúng. Điều đó xảy ra khi và chỉ khi $P(a)$ sai với mỗi $a$, nghĩa là khi $\neg P(a)$ đúng với mỗi $a$. Đó là nghĩa của $\forall x \, \neg P(x)$.
:::

::: lean prop:negate-exists
:::

Trên miền 1, 2, 3, hai mệnh đề trên chính là các luật De Morgan của @prop:de-morgan-logic:
$$ \neg \bigl( P(1) \wedge P(2) \wedge P(3) \bigr) \equiv \neg P(1) \vee \neg P(2) \vee \neg P(3) , $$
và luật tương tự khi đổi chỗ “và” với “hoặc”. Vậy quy tắc đổi lượng từ là luật De Morgan cho một chữ “và” dài và một chữ “hoặc” dài. @fig:quant-negation-swap vẽ quy tắc này như một bước di chuyển dấu $\neg$ từ trái sang phải, vượt qua từng lượng từ. Ở mỗi bước, lượng từ đổi loại.

::: figure fig:quant-negation-swap {fig=f1-negation-swap width=0.9}
Quy tắc đổi lượng từ. Dấu $\neg$ di chuyển sang phải, mỗi lần vượt qua một lượng từ, và mỗi lượng từ mà nó vượt qua đều đổi loại: $\forall$ thành $\exists$ và $\exists$ thành $\forall$. Cuối cùng dấu này đứng trước vị từ.
:::

## Phủ định bằng lời

Một phủ định chỉ có ích khi bạn đọc được nó. Hãy đẩy chữ “không” vào trong xa hết mức có thể, rồi nói kết quả bằng lời thường.

::: example ex:quant-negate-words (Phủ định các mệnh đề về số)
1. “Mỗi số nguyên tố đều là số lẻ.” Bằng ký hiệu: $\forall n, \; n \text{ nguyên tố} \Rightarrow n \text{ lẻ}$. Phủ định là $\exists n, \; \neg(n \text{ nguyên tố} \Rightarrow n \text{ lẻ})$. Theo @ex:stmt-negate-implication, phủ định của một phép kéo theo là “giả thiết và không kết luận”. Vậy phủ định là $\exists n, \; n \text{ nguyên tố} \wedge n \text{ chẵn}$: “có một số nguyên tố là số chẵn”. Phủ định này đúng, và 2 là nhân chứng của nó. Vậy mệnh đề ban đầu sai.
2. “Có một số tự nhiên lớn nhất.” Bằng ký hiệu: $\exists m \in \mathbb{N}, \; \forall n \in \mathbb{N}, \; n \le m$. Phủ định là $\forall m \in \mathbb{N}, \; \exists n \in \mathbb{N}, \; n > m$: “với mỗi số tự nhiên, có một số tự nhiên lớn hơn nó”. Phủ định này đúng: với mỗi $m$, số $m + 1$ lớn hơn $m$.
3. “Mỗi số thực $x > 0$ đều có một căn bậc hai trong $\mathbb{Q}$.” Phủ định là “có một số thực $x > 0$ không có căn bậc hai nào trong $\mathbb{Q}$”. Chương 3 chứng minh rằng $x = 2$ là một số như vậy.
:::

Ở mục 2, dấu $\neg$ đã vượt qua hai lượng từ, và cả hai đều đổi loại. Đó là quy tắc chung: mỗi lượng từ một lần đổi. Vị từ ở cuối cũng bị phủ định, và cùng với nó là mỗi bất đẳng thức: phủ định của $n \le m$ là $n > m$.

## Điều kiện giữ nguyên

Khi có một điều kiện, như trong $\forall x > 0, \; P(x)$, quy tắc đổi lượng từ tác động lên lượng từ và lên vị từ, nhưng không tác động lên điều kiện. Mệnh đề $\forall x > 0, \; P(x)$ có nghĩa là $\forall x, \; x > 0 \Rightarrow P(x)$. Phủ định của nó là $\exists x, \; x > 0 \wedge \neg P(x)$, tức là $\exists x > 0, \; \neg P(x)$. Tương tự, phủ định của $\exists x > 0, \; P(x)$ là $\forall x > 0, \; \neg P(x)$.

::: pitfall pit:quant-negate-condition (Đừng phủ định điều kiện)
Phủ định của “với mỗi $\varepsilon > 0$, $P(\varepsilon)$” là “với một $\varepsilon > 0$ nào đó, không $P(\varepsilon)$”. Nó không phải là “với một $\varepsilon \le 0$ nào đó, không $P(\varepsilon)$”. Điều kiện $\varepsilon > 0$ cho bạn biết chữ đó nhận giá trị ở đâu, và phép phủ định không chuyển chữ đó sang chỗ khác.
:::

::: pitfall pit:quant-not-all (Không phải tất cả không có nghĩa là không có cái nào)
“Không phải tất cả các câu trả lời đều đúng” là phủ định của “tất cả các câu trả lời đều đúng”. Nó có nghĩa là ít nhất một câu trả lời sai. Nó không có nghĩa là tất cả các câu trả lời đều sai. Lời nói hằng ngày làm nhòe điều này: câu tục ngữ tiếng Anh “all that glitters is not gold” (từng chữ là “mọi thứ lấp lánh đều không phải là vàng”) có nghĩa là “không phải mọi thứ lấp lánh đều là vàng”. Trong toán học, hãy viết chữ “không” vào đúng chỗ của nó, trước hay sau lượng từ.
:::

::: check chk:quant-negation
1. Hãy phủ định mỗi mệnh đề, và đẩy chữ “không” vào trong xa hết mức có thể. (a) $\forall x \in \mathbb{R}, \; x^2 > 0$. (b) $\exists n \in \mathbb{N}, \; n^2 = 2n$. (c) $\forall x > 0, \; \exists y > 0, \; y < x$.
2. Với mỗi mệnh đề ở câu 1, mệnh đề đó hay phủ định của nó là mệnh đề đúng? Hãy đưa ra một nhân chứng hoặc một phản ví dụ.
3. Hãy phủ định câu “mỗi học sinh trong lớp đều đã đọc ít nhất một cuốn sách của Tolstoy”, bằng lời thường.
:::
