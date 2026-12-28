---
title: "Hai đồ thị và một đồng xu được giấu"
source: content/D14-computational-complexity/10-interactive-proofs/01-ipsp-opening.md
source_hash: "393feb7b"
translator: agent
reviewed_by: ""
---

## Đồ thị kia

Hai đồ thị là đẳng cấu nếu có một song ánh giữa các đỉnh của chúng đưa cạnh tới cạnh và đưa cặp đỉnh không kề tới cặp đỉnh không kề (@def:graph-isomorphism). Để thuyết phục bạn rằng hai đồ thị đẳng cấu, tôi gửi cho bạn song ánh đó. Để thuyết phục bạn rằng chúng *không* đẳng cấu, tôi không có gì ngắn như vậy để gửi. Trong @fig:ipsp-graphs, đường đi có hai đỉnh bậc $1$ và hình sao có ba đỉnh như vậy. Nhưng nhiều cặp đồ thị không đẳng cấu có các bậc giống hệt nhau. Vậy đừng hỏi tôi lý do. Hãy kiểm tra xem tôi có thấy được sự khác nhau hay không.

1. Bạn tung một đồng xu trong bí mật. Nếu đồng xu cho $0$, bạn lấy đồ thị thứ nhất, và nếu đồng xu cho $1$, bạn lấy đồ thị thứ hai.
2. Bạn đặt tên mới cho các đỉnh theo một thứ tự ngẫu nhiên và gửi cho tôi đồ thị $H$ thu được.
3. Tôi nói cho bạn biết bạn đã lấy đồ thị nào.

Giả sử hai đồ thị không đẳng cấu. Khi đó $H$ đẳng cấu với đúng một trong hai đồ thị. Tôi có thể tìm trong tất cả các song ánh, và câu trả lời của tôi lần nào cũng đúng.

Giả sử hai đồ thị đẳng cấu. Khi đó $H$ không giúp gì cho tôi. Mỗi đồ thị mà bạn có thể gửi đến từ đồ thị thứ nhất và từ đồ thị thứ hai với cùng một xác suất. Vậy dù làm gì, tôi cũng trả lời đúng với xác suất $\frac12$. Sau hai mươi lần lặp lại độc lập, xác suất này là $2^{-20}$, nhỏ hơn một phần triệu.

::: example ex:ipsp-path-star (Đường đi và hình sao)
Cho đồ thị thứ nhất là đường đi $1 - 2 - 3 - 4$, và cho đồ thị thứ hai là hình sao có tâm $1$. Có $4! = 24$ thứ tự của các tên. Đường đi có hai phép đối xứng, là phép đồng nhất và phép đảo chiều. Vậy $24$ thứ tự cho $12$ đường đi khác nhau, mỗi đường đi hai lần. Hình sao có $3! = 6$ phép đối xứng, và có $\frac{24}{6} = 4$ bản sao khác nhau, mỗi tâm một bản sao. Không có đồ thị nào thuộc cả hai danh sách. Trong @fig:ipsp-graphs, bản sao là đường đi $3 - 1 - 4 - 2$, nên đồng xu là $0$.

Bây giờ cho đồ thị thứ hai là chính đường đi $3 - 1 - 4 - 2$. Cả hai kết quả tung dẫn đến cùng $12$ đồ thị, mỗi đồ thị với xác suất $\frac{1}{12}$. Nếu bạn gửi $3 - 1 - 4 - 2$, thì đồng xu là $0$ hoặc $1$, mỗi trường hợp với xác suất $\frac12$.
:::

## Có gì mới ở đây

Cuộc trao đổi ngắn này khác một chứng chỉ (@def:npc-verifier) ở ba điểm.

*Đồng xu.* Bạn chấp nhận một khẳng định sai với một xác suất nhỏ. Điều này đúng với mỗi cặp đồ thị và với mỗi bên chứng minh gian dối, vì xác suất chỉ lấy theo các đồng xu của bạn.

*Câu hỏi.* Câu trả lời của tôi phụ thuộc vào thông điệp của bạn. Một danh sách viết trước mọi câu trả lời của tôi sẽ cần một mục cho mỗi đồ thị $H$ mà bạn có thể gửi.

*Một bí mật.* Tôi không thấy đồng xu của bạn. Nếu tôi thấy đồng xu đó, phép kiểm tra không còn giá trị gì.

Có một điều vẫn như trước: bạn chỉ có thời gian đa thức, và không ai giới hạn khối lượng công việc của người chứng minh.

Từ đây có ba câu hỏi. Bí mật có cần thiết không? @sec:ipsp-public-coins và @sec:ipsp-set-size chỉ ra cách bỏ bí mật đối với các đồ thị. Những tập nào có các cuộc trao đổi như vậy, và ta được thêm bao nhiêu nếu cuộc trao đổi dài? @sec:ipsp-sum-check và @sec:ipsp-shamir trả lời hai câu hỏi này.

::: check chk:ipsp-opening
1. Bạn lấy đồ thị ứng với đồng xu $0$ hoặc $1$, nhưng quên đặt tên mới cho các đỉnh. Điều gì hỏng với hai đồ thị đẳng cấu nhưng không bằng nhau?
2. Bạn luôn dùng cùng một thứ tự cho các tên mới, và tôi biết điều đó. Phần nào của lập luận không còn đúng?
3. Đồ thị thứ nhất là đồ thị đầy đủ có bốn đỉnh, và đồ thị thứ hai là đồ thị có bốn đỉnh và không có cạnh. Bạn có thể gửi bao nhiêu đồ thị $H$ khác nhau?
:::
