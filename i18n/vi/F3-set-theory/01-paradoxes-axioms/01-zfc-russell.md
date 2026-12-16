---
title: Quy tắc tạo tập ngây thơ và nghịch lý Russell
source: content/F3-set-theory/01-paradoxes-axioms/01-zfc-russell.md
source_hash: "889a9891"
translator: agent
reviewed_by: ""
---

Lấy tính chất “$x$ là một số tự nhiên lớn hơn 5”. Nó xác định tập $\{6, 7, 8, \dots\}$. Lấy tính chất “$x$ là một tập có hai phần tử”. Nó có xác định một tập không? Trong F1 câu trả lời có vẻ là có, vì mỗi tính chất có vẻ xác định tập các đối tượng có tính chất đó. Mục này chỉ ra rằng câu trả lời là không, và lý do không phải là một chi tiết nhỏ. Một số tính chất không xác định tập nào cả.

## Quy tắc tạo tập

Những người viết đầu tiên về tập hợp, Cantor và Frege, dùng tập hợp như ngoại diên của các tính chất. Quy tắc mà họ dùng được gọi là quy tắc tạo tập (comprehension).

> *Quy tắc tạo tập ngây thơ.* Với mỗi tính chất $P(x)$ có một tập $\{x : P(x)\}$ mà các phần tử của nó đúng là các đối tượng $x$ có tính chất $P$.

Quy tắc này tự nhiên, và phần lớn các tập của F1 đến từ nó. Tập $\{x \in \mathbb{R} : x^2 < 2\}$ đến từ tính chất “$x$ là một số thực và $x^2 < 2$”. Tập rỗng đến từ tính chất “$x \ne x$”. Nếu quy tắc này đúng, nó sẽ cho một công cụ duy nhất cho cả lý thuyết tập hợp.

Quy tắc này không đúng. Tháng Sáu năm 1902 Bertrand Russell viết cho Gottlob Frege rằng nó dẫn tới một mâu thuẫn, và Frege trả lời rằng nền móng của công trình của ông về số học đã mất [@vanheijenoort1967]. F1 đã chứng minh mâu thuẫn này ở @thm:russell. Ở đây ta chứng minh lại nó, dưới dạng mà chương này dùng.

## Nghịch lý Russell

::: example ex:zfc-russell-set (Tập hợp Russell)
Cho $R$ là tập hợp tất cả các tập $x$ với $x \notin x$. Phần lớn các tập mà bạn biết đều thuộc $R$. Tập $\{1, 2\}$ không là một phần tử của chính nó, nên $\{1, 2\} \in R$. Tập $\mathbb{N}$ không phải là một số tự nhiên, nên $\mathbb{N} \in R$. Một tập $x$ với $x \in x$ sẽ rất lạ, và không tập nào của F1 như vậy. Nhưng quy tắc tạo tập không cấm những tập như thế, và nó nói rằng $R$ là một tập.
:::

Bây giờ hãy hỏi liệu $R \in R$ hay không. @fig:zfc-russell cho thấy hai trường hợp.

- Nếu $R \in R$, thì $R$ có tính chất xác định $R$, nên $R \notin R$.
- Nếu $R \notin R$, thì $R$ có tính chất “$x \notin x$”, nên $R \in R$.

Mỗi trường hợp dẫn tới trường hợp kia, nên $R \in R$ khi và chỉ khi $R \notin R$. Đây là một mâu thuẫn. Vậy quy tắc tạo tập là sai: tính chất “$x \notin x$” không xác định tập nào. Lập luận này là **nghịch lý Russell**.

::: figure fig:zfc-russell {fig=f3-zfc-russell width=0.85}
Hai trường hợp của nghịch lý Russell. Trái: nếu $R$ ở bên trong tập hợp $R$, thì nó không qua được phép thử $x \notin x$, nên nó phải ở bên ngoài. Phải: nếu $R$ ở bên ngoài, nó qua được phép thử, nên nó phải ở bên trong. Các mũi tên đi vòng quanh, và không trường hợp nào ổn định.
:::

Chứng minh không dùng sự kiện nào về tập hợp. Nó chỉ dùng logic của một quan hệ $\in$. Giả sử một $r$ nào đó có tính chất rằng, với mọi $x$, $x \in r$ khi và chỉ khi $x \notin x$. Lấy $x = r$: khi đó $r \in r$ khi và chỉ khi $r \notin r$, điều này sai. Vậy không $r$ nào có tính chất này. Cùng lập luận đó chỉ ra rằng không người thợ cạo nào cạo râu cho đúng những người không tự cạo râu. Ta dùng dạng này của lập luận trong @thm:zfc-no-universal-set, và Mục 1.8 viết nó trong Lean.

## Nghịch lý Cantor

Định lý Cantor cho một nghịch lý thứ hai. Theo @thm:cantor-power-set, không tập $A$ nào có một toàn ánh lên tập lũy thừa $\mathcal{P}(A)$ của nó. Giả sử quy tắc tạo tập cho tập $U = \{x : x = x\}$ của mọi tập. Mỗi tập con của $U$ là một tập, nên nó là một phần tử của $U$, và $\mathcal{P}(U) \subseteq U$. Khi đó ánh xạ gửi $x$ tới $x$ khi $x \subseteq U$, và tới $\emptyset$ trong trường hợp còn lại, là một toàn ánh từ $U$ lên $\mathcal{P}(U)$. Điều này mâu thuẫn với định lý Cantor. Cantor mô tả một nghịch lý loại này trong một bức thư gửi Dedekind năm 1899, được dịch trong tuyển tập nguồn của van Heijenoort [@vanheijenoort1967]. Mỗi tập là một tập con của $U$, nên ánh xạ gửi mỗi $x$ tới $x$. Khi đó chứng minh định lý Cantor dựng tập đường chéo $\{x \in U : x \notin x\}$, chính là tập $R$ của Russell. Vậy hai nghịch lý là một lập luận.

## Nghịch lý Burali-Forti

Có một nghịch lý thứ ba, về các số thứ tự, mà Chương 3 định nghĩa. Các số thứ tự được sắp thứ tự tốt theo độ lớn. Nếu chúng tạo thành một tập, thì tập đó sẽ là một số thứ tự lớn hơn mỗi số thứ tự, nên lớn hơn chính nó. Đây là nghịch lý Burali-Forti. Ở đây ta phát biểu nó chỉ để gọi tên, và Chương 3 chứng minh nó đầy đủ. Nó cho thấy tập hợp tất cả các số thứ tự không phải là một tập.

## Lối thoát

Ba nghịch lý có một nguồn gốc chung. Mỗi nghịch lý lấy một tập hợp quá lớn, tập hợp tất cả các tập có một tính chất nào đó, và coi nó như một tập. Các tiên đề năm 1908 của Zermelo [@zermelo1908] loại bỏ nguồn gốc đó. Chúng chỉ cho phép bạn lập $\{x : P(x)\}$ khi bạn cắt nó ra từ một tập $A$ mà bạn đã có:
$$ \{x \in A : P(x)\} . $$
Đây là tiên đề tách của Mục 1.3. Các tiên đề khác nói rằng một số tập tồn tại: tập rỗng, các cặp, các hợp, các tập lũy thừa, một tập vô hạn, và các ảnh. Với quy tắc này, lập luận của Russell không còn cho một mâu thuẫn. Nó cho một định lý: với mỗi tập $A$, tập $\{x \in A : x \notin x\}$ không phải là một phần tử của $A$. Vậy không tập nào chứa mọi tập (@thm:zfc-no-universal-set).

Có một lối thoát thứ hai, mà Russell đề xuất năm 1908 [@russell1908]. Mỗi đối tượng có một kiểu, và một tập chỉ có thể chứa các đối tượng có kiểu thấp hơn, nên câu hỏi “$x \in x$?” không thể đặt ra. Lý thuyết kiểu của Lean đến từ ý tưởng này, và Mục 1.8 cho thấy nó xử lý tập hợp như thế nào. Cuốn sách này theo Zermelo, và các tập của nó đều sống trong một vũ trụ với một quan hệ $\in$.

::: check chk:zfc-russell
1. Cho $A = \{1, \{1\}, \{\{1\}\}\}$. Những phần tử $x$ nào của $A$ thỏa $x \in A$ và $x \notin x$? Tập $\{x \in A : x \notin x\}$ có phải là một phần tử của $A$ không?
2. Trong dạng người thợ cạo của lập luận, cái gì đóng vai trò của $r$, và cái gì đóng vai trò của $x \in y$?
3. Vì sao tập đường chéo trong chứng minh định lý Cantor, với ánh xạ trong văn bản, bằng tập của Russell?
:::
