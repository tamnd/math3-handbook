---
title: "Một tập dùng đến chính nó"
source: content/F13-proof-theory/12-beyond-predicativity/01-impd-opening.md
source_hash: "ee7a8dd4"
translator: agent
reviewed_by: ""
---

Gọi $I$ là tập những người nghe được tin đồn. Số 28 có thuộc $I$ không? Có: người 1 gọi cho 2, người 2 gọi cho 7, người 7 gọi cho 14, và 14 gọi cho 28. Số 10 có thuộc $I$ không? Chỉ có 5 và 3 gọi cho 10, và không ai gọi cho 3 hay 5. Vậy không ai trong nhóm gọi cho 10, và câu trả lời là “không”.

## Hai cách để biết

Với 28, ta đã dùng một chuỗi cuộc gọi bắt đầu từ 1. Chuỗi này chỉ ra một phần tử *từ bên trong*. Với 10, ta cũng có thể lập luận *từ bên ngoài*. Tập mọi số nguyên dương trừ 3, 5 và 10 là đóng: nó chứa 1, và cùng với $n$ nó chứa $2n$ và $3n + 1$. Vậy có một tập đóng không chứa 10, và 10 không thuộc tập đóng nhỏ nhất.

Hai cách này khớp với nhau nếu ta viết một bước thành một ánh xạ $\Phi$ từ tập hợp đến tập hợp:
$$ \Phi(X) = \{ 1 \} \cup \{ 2n : n \in X \} \cup \{ 3n + 1 : n \in X \} . $$ {#eq:impd-rumor}

Một tập $X$ là đóng nếu $\Phi(X) \subseteq X$. Từ bên trong, ta bắt đầu với tập rỗng và áp dụng $\Phi$ hết lần này đến lần khác. Ta nói rằng $x$ có *giai đoạn* $n$ nếu nó được đưa vào ở vòng $n$. Vậy 1 có giai đoạn 0, và 28 có giai đoạn 4. Từ bên ngoài, $I$ là giao của mọi tập đóng:
$$ x \in I \quad \Longleftrightarrow \quad \forall X \, \bigl( \Phi(X) \subseteq X \rightarrow x \in X \bigr) . $$ {#eq:impd-outside}

Vế phải nói về mọi tập hợp số, và $I$ là một trong số đó. Đối với một người làm ra các tập hợp lần lượt từng tập một, theo các tầng như trong @sec:pdic-ramified, đây là một vòng luẩn quẩn. Người ấy có thể lấy giao của mọi tập đóng *ở các tầng thấp hơn*, và kết quả ở một tầng cao hơn. Từ định nghĩa không suy ra được rằng kết quả này nhỏ hơn mỗi tập đóng ở *chính tầng của nó*.

Ở đây vòng luẩn quẩn không gây hại, vì cách nhìn từ bên trong cho ta cùng một tập. Mỗi số chỉ cần hữu hạn vòng, và “có một chuỗi hữu hạn các cuộc gọi từ 1 đến $x$” là một công thức số học. Nhưng ta gặp may như vậy là có lý do: một người chỉ cần *một* cuộc gọi là đã ở trong nhóm. Nếu có thứ chỉ được đưa vào sau vô hạn thứ khác thì sao?

## Một trò chơi không có cận

Hai người chơi lần lượt đi. Người nào không đi được thì thua, và ta không quan tâm ai thắng. Ta chỉ hỏi: trò chơi có kết thúc sau hữu hạn nước đi hay không, dù người chơi đi thế nào? Ta gọi một vị trí là *an toàn* nếu trò chơi từ đó luôn kết thúc như vậy.

::: example ex:impd-game (Nói một số)
Vị trí $k$, với $k$ là một số tự nhiên, có đúng một nước đi, đến $k - 1$, còn vị trí 0 không có nước đi nào. Ở vị trí *nói*, người chơi nói một số tự nhiên $k$ tùy ý, và số này là vị trí tiếp theo. Ở vị trí *bắt đầu*, nước đi duy nhất là đến *nói*. Còn một vị trí nữa là *bỏ lượt*, với đúng một nước đi, lại đến *bỏ lượt*.

Một vị trí là an toàn nếu mỗi nước đi từ nó dẫn đến một vị trí an toàn. Vậy các vị trí an toàn lại được đưa vào theo từng vòng. Ở vòng 0, vị trí 0 được đưa vào, vì nó không có nước đi nào. Vị trí 1 được đưa vào ở vòng 1, và $k$ được đưa vào ở vòng $k$. Khi nào thì *nói* được đưa vào? Mọi vị trí $0, 1, 2, \dots$ phải có mặt trước đó. Điều này xảy ra sau tất cả các vòng hữu hạn, và không sớm hơn. Vậy *nói* có giai đoạn $\omega$, và *bắt đầu* có giai đoạn $\omega + 1$ (@fig:impd-game). Vị trí *bỏ lượt* không bao giờ được đưa vào.
:::

::: figure fig:impd-game {fig=f13-impd-game width=0.9}
Các vị trí của trò chơi cùng với giai đoạn của chúng. Mỗi nước đi dẫn đến một vị trí có giai đoạn nhỏ hơn, nên không ván chơi nào bắt đầu ở *bắt đầu* là vô hạn. Vị trí *bỏ lượt* không có giai đoạn.
:::

Từ *bắt đầu*, mỗi ván chơi đều kết thúc, nhưng trước khi số đầu tiên được nói ra, không ai đưa ra được một cận cho độ dài của ván chơi. Giai đoạn $\omega + 1$ là câu trả lời chính xác cho câu hỏi trò chơi có thể kéo dài bao lâu. Trong những trò chơi khác, các giai đoạn đi xa hơn nhiều. Trong chương này, ta đặt ra ba câu hỏi về những định nghĩa như vậy. Hai cách nhìn có luôn khớp với nhau không? Ta chứng minh được gì nếu được phép dùng những tập như vậy? Và các giai đoạn mà một lý thuyết kiểm soát được đi xa đến đâu?

::: check chk:impd-opening

1. Số 85 có thuộc $I$ không? Nếu có, giai đoạn của nó là bao nhiêu?
2. Vì sao tập mọi số nguyên dương không phải là bội của 3 là đóng?
3. Thêm vào trò chơi một vị trí *mới*, với các nước đi đến *bắt đầu* và đến 5. Giai đoạn của nó là bao nhiêu?
:::
