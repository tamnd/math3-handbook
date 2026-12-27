---
title: "Mô hình tiên tri ngẫu nhiên"
source: content/C9-cryptography/04-hash-functions/07-hmsg-random-oracle.md
source_hash: "36bdd9eb"
translator: agent
reviewed_by: ""
---

Nhiều lược đồ của các chương sau dùng một hàm băm theo những cách mà tính kháng va chạm không bao quát được. Một khóa được dẫn xuất thành $H(x)$ từ một bí mật $x$, một thông điệp được ký thông qua $H(m)$, một câu hỏi thách đấu được tính bằng giá trị băm của một thông điệp đầu tiên. Chứng minh của các lược đồ này cần nhiều hơn: giá trị $H(x)$ phải trông như ngẫu nhiên đối với bất kỳ ai chưa tính giá trị đó. Bellare và Rogaway đề xuất phát biểu điều này thành một mô hình [@bellarerogaway1993]. Trong chứng minh, hàm băm là một hàm ngẫu nhiên mà mọi bên đều có thể truy vấn. Trong thực tế, hàm này được thay bằng một hàm thực tế như SHA-256.

::: definition def:hmsg-random-oracle (Mô hình tiên tri ngẫu nhiên)
Cho $\ell$ là một đa thức. Một tiên tri ngẫu nhiên với đầu ra $\ell(\lambda)$ bit trả lời các truy vấn $x \in \{0,1\}^*$ như sau: một truy vấn mới nhận một xâu phân phối đều $H(x) \in \{0,1\}^{\ell(\lambda)}$, độc lập với mọi câu trả lời trước đó, và một truy vấn lặp lại nhận lại đúng câu trả lời cũ. Trong **mô hình tiên tri ngẫu nhiên**, các thuật toán của một lược đồ, người thách đấu và kẻ tấn công đều có quyền truy cập cùng một tiên tri ngẫu nhiên $H$, và chỉ biết được các giá trị của $H$ thông qua truy vấn. Các xác suất của một trò chơi cũng được lấy theo các câu trả lời của $H$. Một lược đồ là an toàn trong mô hình tiên tri ngẫu nhiên nếu mọi kẻ tấn công hiệu quả, hỏi nhiều nhất là một số đa thức truy vấn, đều có lợi thế không đáng kể trong trò chơi của lược đồ.
:::

Người thách đấu có thể vận hành máy tiên tri bằng một bảng ban đầu rỗng. Với một truy vấn $x$, người thách đấu tìm $x$ trong bảng. Nếu $x$ có trong bảng, người thách đấu trả về giá trị đã lưu; nếu không có, người thách đấu lấy một $y$ phân phối đều, lưu cặp $(x, y)$ và trả về $y$. Khi đó các câu trả lời có đúng phân phối như trong định nghĩa, và bảng không bao giờ chứa nhiều cặp hơn số truy vấn đã có. Chính bảng lười này làm cho mô hình hữu ích trong các chứng minh.

Một tiên tri ngẫu nhiên có mọi tính chất của Mục 4.3. Một kẻ tấn công hỏi $q$ truy vấn thấy $q$ giá trị phân phối đều và độc lập trên các đầu vào khác nhau, nên theo @prop:hmsg-birthday-attack, kẻ tấn công tìm ra một va chạm với xác suất không vượt quá $q(q-1)/2^{\ell+1}$. Để tìm một nghịch ảnh của một giá trị cho trước, mỗi truy vấn trúng giá trị đó với xác suất $2^{-\ell}$, nên $q$ truy vấn thành công với xác suất không vượt quá $q/2^{\ell}$.

## Một chứng minh được làm gì với máy tiên tri

Một chứng minh trong mô hình dùng ba sự kiện về máy tiên tri, và mỗi sự kiện đều sai với một hàm thực tế như SHA-256.

1. Một giá trị mà chưa ai hỏi đến là chưa biết. Cho đến khi có một bên truy vấn $x$, giá trị $H(x)$ có phân phối đều và độc lập với mọi thứ trong trò chơi. Một kẻ tấn công không bao giờ hỏi $x$ thì không biết gì về $H(x)$ hơn là về một đồng xu mà kẻ tấn công chưa bao giờ thấy.
2. Phép quy dẫn thấy các truy vấn. Một phép quy dẫn $\mathcal{B}$ chạy một kẻ tấn công $\mathcal{A}$ thì tự mình trả lời các truy vấn gửi đến máy tiên tri của $\mathcal{A}$, nên $\mathcal{B}$ thấy mọi xâu mà $\mathcal{A}$ băm. Nếu $\mathcal{A}$ chỉ có thể thắng sau khi đã băm một bí mật, thì $\mathcal{B}$ tìm thấy bí mật đó trong danh sách các truy vấn. Việc này được gọi là quan sát các truy vấn.
3. Phép quy dẫn có thể chọn các câu trả lời. Phép quy dẫn $\mathcal{B}$ có thể trả lời một truy vấn bằng bất kỳ giá trị nào mình muốn, miễn là các giá trị đưa ra có đúng phân phối: phân phối đều, độc lập, và như nhau cho một truy vấn lặp lại. Việc này được gọi là đặt trước câu trả lời của máy tiên tri.

@ex:hmsg-ro-prf ở dưới cho thấy sự kiện thứ hai hoạt động. Ở đó kẻ tấn công không thấy khác biệt nào cho đến khi kẻ tấn công hỏi $H$ một xâu bắt đầu bằng khóa, và một phép quy dẫn quan sát các truy vấn thì thấy truy vấn này. Sự kiện thứ ba là cốt lõi của một chứng minh trong Chương 8, cho chữ ký RSA $H(m)^d \bmod N$. Phép quy dẫn nhận một câu hỏi thách đấu $y$ và phải tìm căn $y^d$ của $y$. Phép quy dẫn trả lời một trong các truy vấn băm của kẻ tấn công bằng $y$, và trả lời các truy vấn còn lại bằng những giá trị $r^e$ với $r$ ngẫu nhiên, mà phép quy dẫn biết chữ ký $r$ của chúng. Cả hai loại câu trả lời đều có phân phối đều, nên kẻ tấn công thấy một tiên tri ngẫu nhiên. Nếu kẻ tấn công giả mạo được một chữ ký trên thông điệp có giá trị băm là $y$, thì kẻ tấn công đã tính được $y^d$.

::: example ex:hmsg-ro-prf (Một tiên tri ngẫu nhiên có khóa là một hàm giả ngẫu nhiên)
Cho $H$ là một tiên tri ngẫu nhiên với đầu ra $\ell$ bit, và đặt $F_k(x) = H(k \,\|\, x)$ với một khóa $k \leftarrow \{0,1\}^\lambda$. Cho $\mathcal{A}$ là một bộ phân biệt truy vấn máy tiên tri hàm của mình. Bộ phân biệt này cũng hỏi nhiều nhất là $q$ truy vấn đến $H$. Trong thế giới thật, máy tiên tri hàm của bộ phân biệt là $F_k$. Trong thế giới ngẫu nhiên, máy tiên tri hàm là một hàm ngẫu nhiên $R$, được lấy độc lập với $H$. Ta khẳng định rằng hai xác suất cho đầu ra 1 chênh nhau không quá $q/2^{\lambda}$.

Gọi Xấu là biến cố $\mathcal{A}$ hỏi $H$ một xâu có dạng $k \,\|\, x$. Cho đến khi Xấu xảy ra, hai thế giới cho $\mathcal{A}$ cùng một phân phối của các câu trả lời. Trong thế giới thật, mỗi giá trị mới $H(k \,\|\, x)$ là một xâu phân phối đều mà không câu trả lời nào khác đã dùng, và $R(x)$ trong thế giới ngẫu nhiên cũng vậy. Vậy hai thế giới như nhau, trừ khi Xấu xảy ra, và bổ đề về hiệu (@lem:secd-difference) chặn hiệu bởi $\Pr[\text{Xấu}]$. Ta tính xác suất này trong thế giới ngẫu nhiên, nơi không điều gì mà $\mathcal{A}$ thấy phụ thuộc vào $k$. Mỗi truy vấn trong $q$ truy vấn đến $H$ bắt đầu bằng $k$ với xác suất không vượt quá $2^{-\lambda}$, nên $\Pr[\text{Xấu}] \le q/2^{\lambda}$.

Cùng cấu trúc đó với SHA-256 thay cho $H$ là mã xác thực $H(k \,\|\, m)$ của Mục 4.4, và mã xác thực này bị phá bởi phép mở rộng độ dài (@prop:hmsg-length-extension). Chứng minh là đúng, và lý do nằm ở mô hình: SHA-256 được xây dựng từ một hàm nén, còn một tiên tri ngẫu nhiên không có cấu trúc bên trong nào như vậy.
:::

Ví dụ cho thấy cái giá của mô hình. Một chứng minh trong mô hình chỉ ra rằng một tấn công phải dùng một tính chất nào đó của hàm băm thực tế mà một hàm ngẫu nhiên không có. Với SHA-256 và phép mở rộng độ dài, có một tính chất như vậy, và một chứng minh tốt trong mô hình không thấy được tính chất đó. Vì vậy những người thiết kế tránh những cách dùng mà ở đó một tính chất như vậy được biết là có ích cho kẻ tấn công: với một hàm băm có khóa, họ dùng HMAC hoặc SHA-3 của Mục 4.5, không dùng $\mathrm{SHA256}(k \,\|\, m)$.

::: pitfall pit:hmsg-domains (Một máy tiên tri cho hai nhiệm vụ)
Một chứng minh cần hai tiên tri ngẫu nhiên độc lập $H_1$ và $H_2$ thì không còn đúng khi một lược đồ dùng cùng một SHA-256 cho cả hai: kẻ tấn công có thể hỏi $H_1(x)$ và biết được $H_2(x)$. Hãy tách các đầu vào bằng một byte đầu cố định, $H_1(x) = H(\texttt{01} \,\|\, x)$ và $H_2(x) = H(\texttt{02} \,\|\, x)$. Khi đó hai tiên tri ngẫu nhiên được tạo ra từ một tiên tri ngẫu nhiên, vì các truy vấn của chúng không bao giờ gặp nhau. Các cây của Mục 4.6 dùng cùng quy tắc này (@exr:hmsg-tree-domains).
:::

## Một lập luận kinh nghiệm, không phải một định lý

Một hàm băm thực tế là một chương trình cố định, và ai cũng có thể đọc chương trình đó. Một tiên tri ngẫu nhiên hoàn toàn không phải là một chương trình. Vì vậy một chứng minh trong mô hình không phải là một chứng minh về bất kỳ lược đồ thực tế nào; đó là một lập luận kinh nghiệm (heuristic) cho thấy không tấn công nào thành công được nếu tấn công đó chỉ dùng hàm băm như một hộp đen. Canetti, Goldreich và Halevi đã chỉ ra rằng khoảng cách này có thể là hoàn toàn [@canettigoldreichhalevi2004]. Có những hệ chữ ký và hệ mã hóa an toàn trong mô hình tiên tri ngẫu nhiên nhưng không an toàn với mọi cách cài đặt máy tiên tri bằng một họ hàm.

Ý tưởng của họ, nói đơn giản: trước hết người ký kiểm tra xem thông điệp có phải là văn bản của một chương trình tính hàm băm mà người ký dùng. Nếu phép kiểm tra thành công, người ký để lộ khóa bí mật của mình. Với một tiên tri ngẫu nhiên, phép kiểm tra thất bại, ngoại trừ với một xác suất không đáng kể, vì không chương trình ngắn nào đoán trước được một hàm ngẫu nhiên. Với một họ thực tế bất kỳ, kẻ tấn công gửi văn bản của chính chương trình của họ hàm đó, và phép kiểm tra thành công. @exr:hmsg-cgh yêu cầu trình bày phác thảo lập luận này. Các lược đồ đang được dùng không kiểm tra thông điệp của mình theo cách này. Mô hình vẫn là một lập luận kinh nghiệm, và các chứng minh không dùng mô hình, như trong các Mục 4.4 và 4.6 và cho phép mã hóa của Chương 6, được ưu tiên khi có những chứng minh như vậy.

::: check chk:hmsg-random-oracle
1. Một kẻ tấn công hỏi $2^{40}$ truy vấn đến một tiên tri ngẫu nhiên với đầu ra 128 bit. Hãy tìm một cận trên cho xác suất để kẻ tấn công tìm ra một va chạm.
2. Một phép quy dẫn muốn đặt trước câu trả lời $H(x) = y$, nhưng kẻ tấn công đã hỏi $H(x)$ từ trước và đã nhận một giá trị khác. Vì sao bây giờ phép quy dẫn không thể thay đổi câu trả lời?
3. @ex:hmsg-ro-prf chứng minh rằng $H(k \,\|\, m)$ là một hàm giả ngẫu nhiên. Vì sao điều này không làm cho $\mathrm{SHA256}(k \,\|\, m)$ trở thành một mã xác thực tốt?
:::
