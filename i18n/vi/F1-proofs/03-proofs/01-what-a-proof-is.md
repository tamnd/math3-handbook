---
title: Chứng minh là gì
source: content/F1-proofs/03-proofs/01-what-a-proof-is.md
source_hash: "260ee535"
translator: agent
reviewed_by: ""
---

Ở tòa án, một nhân chứng có thể nói “Tôi đã thấy điều đó”, và thẩm phán phải quyết định có tin nhân chứng hay không. Trong toán học, không ai phải tin ai. Một chứng minh đưa ra từng bước cùng với lý do của bước đó, và mỗi người đọc có thể kiểm tra từng bước. Khi mọi bước đều qua được phép kiểm tra, mệnh đề là đúng, và nó mãi mãi đúng. Mục này nói một bước được phép dùng những gì.

## Tiên đề, định nghĩa và định lý

Một chuỗi lý lẽ phải bắt đầu từ đâu đó. Nếu mỗi lý lẽ lại cần một lý lẽ trước nó, thì chuỗi không bao giờ bắt đầu được. Vì thế toán học cố định một vài mệnh đề ban đầu mà nó không chứng minh. Một **tiên đề** là một mệnh đề mà ta chấp nhận không cần chứng minh, làm điểm xuất phát.

Trong cuốn sách này, các tiên đề là những quy tắc của đại số mà bạn đã biết ở trường phổ thông, cho các số nguyên và cho các số thực. Sau đây là một vài quy tắc trong số đó. Với mọi số $a$, $b$ và $c$:

1. $a + b = b + a$ và $ab = ba$ (luật giao hoán);
2. $(a + b) + c = a + (b + c)$ và $(ab)c = a(bc)$ (luật kết hợp);
3. $a(b + c) = ab + ac$ (luật phân phối);
4. $a + 0 = a$, $a \cdot 1 = a$ và $a + (-a) = 0$.

N1 xây dựng lại các số thực từ đầu, xuất phát từ một danh sách ngắn các tiên đề. Ở đây ta dùng các quy tắc ở trường phổ thông đúng như chúng vốn có.

Một định nghĩa đặt tên cho một ý tưởng, và nó nói chính xác khi nào cái tên đó được dùng. Chẳng hạn, @sec:direct-proof định nghĩa số nguyên chẵn. Sau định nghĩa đó, “$n$ là số chẵn” có nghĩa đúng như định nghĩa nói, không hơn không kém. Trong một chứng minh, bạn có thể thay một từ bằng định nghĩa của nó vào bất kỳ lúc nào, và thay định nghĩa trở lại bằng từ đó.

Một **định lý** là một mệnh đề có chứng minh. Khi một định lý đã được chứng minh, các chứng minh sau đó có thể dùng nó làm lý lẽ. Các định lý nhỏ hơn thường được gọi là mệnh đề, và một bổ đề là một định lý đóng vai trò một bước để đi tới một định lý lớn hơn. Một hệ quả là một định lý suy ra nhanh từ định lý đứng trước nó. Bốn từ này nói một kết quả quan trọng đến mức nào, chứ không nói nó đúng đến mức nào.

::: definition def:proof (Chứng minh)
Một **chứng minh** của một mệnh đề là một danh sách hữu hạn các mệnh đề, kết thúc bằng chính mệnh đề đó. Mỗi mệnh đề trong danh sách là một tiên đề, một định nghĩa, một định lý đã được chứng minh trước đó, một giả thiết của mệnh đề cần chứng minh, hoặc suy ra từ các mệnh đề đứng trước nó trong danh sách bằng một quy tắc của logic.
:::

::: lean def:proof
:::

Các quy tắc của logic là những quy tắc ở Chương 1 và Chương 2: modus ponens, các luật tương đương và các quy tắc cho lượng từ. Một chứng minh trong sách không gọi tên từng quy tắc. Nó viết các bước thành câu, và bỏ qua những bước mà người đọc tự điền vào được không chút khó khăn. Dù vậy, mỗi bước vẫn phải là một bước mà bạn điền vào được.

::: example ex:pf-chain (Một chuỗi lý lẽ)
Ta chứng minh rằng $(a + b)^2 = a^2 + 2ab + b^2$ với mọi số thực $a$ và $b$. Mỗi bước có lý do của nó ở bên phải:

1. $(a + b)^2 = (a + b)(a + b)$, theo định nghĩa của bình phương;
2. $= (a + b)a + (a + b)b$, theo luật phân phối;
3. $= a^2 + ba + ab + b^2$, theo luật phân phối và luật giao hoán, mỗi luật hai lần;
4. $= a^2 + ab + ab + b^2$, theo luật giao hoán $ba = ab$;
5. $= a^2 + 2ab + b^2$, vì $ab + ab = 1 \cdot ab + 1 \cdot ab = (1 + 1)ab$ theo luật phân phối.

Mỗi dòng chỉ dùng dòng ngay trước nó và một quy tắc. Bạn đã học công thức này ở trường phổ thông. Bây giờ bạn biết vì sao nó đúng với mọi số, chứ không chỉ với những số bạn đã thử.
:::

## Dạng của một chứng minh

Phần lớn các định lý có dạng “nếu $P$ thì $Q$”, thường có thêm một cụm “với mọi” ở đầu. Mệnh đề $P$ là giả thiết và $Q$ là kết luận. Có một vài dạng chứng minh chuẩn cho một mệnh đề như vậy. @fig:pf-proof-shapes vẽ bốn dạng trong số đó, và các mục tiếp theo lần lượt trình bày từng dạng.

::: figure fig:pf-proof-shapes {fig=f1-proof-shapes width=0.95}
Bốn dạng chứng minh của “nếu $P$ thì $Q$”. (a) Trực tiếp: xuất phát từ $P$ và đi tới $Q$. (b) Phản đảo: xuất phát từ $\neg Q$ và đi tới $\neg P$. (c) Phản chứng: xuất phát từ $P$ và $\neg Q$ cùng lúc và đi tới một mệnh đề sai. (d) Chia trường hợp: chia $P$ thành các trường hợp, và đi tới $Q$ trong mỗi trường hợp.
:::

Một chứng minh cho một mệnh đề có “với mọi” bắt đầu bằng một đối tượng tùy ý, như ở @sec:for-all-there-exists. “Cho $n$ là một số nguyên” có nghĩa là: $n$ là một số nguyên, và chứng minh không dùng gì về nó ngoài việc nó là một số nguyên. Vì thế chứng minh đúng theo cùng một cách với mỗi số nguyên. Một chứng minh cho một mệnh đề có “tồn tại” đưa ra một nhân chứng và kiểm tra nó.

::: pitfall pit:pf-examples-not-proof (Các ví dụ không phải là chứng minh)
Việc kiểm tra các ví dụ không chứng minh được một mệnh đề về vô số đối tượng. Các ví dụ có thể gợi cho bạn một phỏng đoán, và có thể cho bạn thấy vì sao mệnh đề có lẽ đúng. Nhưng chứng minh phải xét một đối tượng tùy ý. Ngay cả một tỉ lần kiểm tra vẫn để lại vô số trường hợp chưa được kiểm tra.
:::

::: remark rem:pf-how-to-read (Cách đọc một chứng minh)
Hãy đọc một chứng minh với cây bút chì trong tay. Sau mỗi câu, hãy hỏi: lý do của bước này là gì? Đó là một định nghĩa, một tiên đề, một định lý đã có, hay một giả thiết? Nếu bạn không gọi tên được lý do, hãy viết các bước còn thiếu ra lề cho đến khi gọi tên được. Một chứng minh mà bạn đã kiểm tra theo cách đó là của chính bạn.
:::

::: check chk:pf-what
1. Trong @ex:pf-chain, dòng nào dùng giả thiết “$a$ và $b$ là các số thực”? Điều gì sẽ thay đổi nếu xét các số nguyên?
2. Câu “tổng của hai số lẻ là số chẵn, vì $1 + 3 = 4$, $3 + 5 = 8$ và $5 + 7 = 12$” có phải là một chứng minh không? Vì sao?
3. Hãy chỉ ra giả thiết và kết luận của “nếu một tam giác có một góc vuông thì hai góc còn lại của nó có tổng bằng $90°$”.
:::
