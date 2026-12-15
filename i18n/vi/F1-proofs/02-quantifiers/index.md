---
title: Lượng từ
source: content/F1-proofs/02-quantifiers/index.md
source_hash: "22ab0881"
translator: agent
reviewed_by: ""
---

Một khách sạn có một trăm phòng, và mỗi cửa phòng mở bằng một tấm thẻ. Người quản lý nói thế này: với mỗi cửa, có một tấm thẻ mở được nó. Người dọn phòng nói thế này: có một tấm thẻ mở được mỗi cửa. Hai câu dùng cùng những từ theo một thứ tự khác, nhưng chúng không nói cùng một điều. Người quản lý nói về một trăm tấm thẻ, mỗi cửa một thẻ, và các thẻ này có thể khác nhau hết. Người dọn phòng nói về một tấm thẻ, thẻ vạn năng, mở được mọi cửa. @fig:quant-opening vẽ hai khách sạn. Nếu người dọn phòng nói đúng, thì người quản lý cũng nói đúng. Chiều ngược lại không đúng: một khách sạn có thể có một thẻ cho mỗi cửa mà không có thẻ vạn năng nào.

::: figure fig:quant-opening {fig=f1-quantifiers-opening width=0.9}
Thẻ và cửa. Một mũi tên từ một thẻ đến một cửa nghĩa là thẻ đó mở được cửa đó. (a) Mỗi cửa có thẻ riêng của nó: với mỗi cửa có một tấm thẻ. (b) Một thẻ vạn năng mở được mỗi cửa: có một tấm thẻ cho mọi cửa.
:::

Các cụm “với mỗi” và “có một” là các lượng từ. Chúng cho bạn biết một câu đúng với bao nhiêu đối tượng: với tất cả, hay với ít nhất một. Chương 1 làm việc với các mệnh đề trọn vẹn, chẳng hạn “trời mưa”. Nó gác lại các câu có một chữ, chẳng hạn “$x > 3$”. Chương này đưa các chữ vào. Một câu có một chữ trở thành một mệnh đề khi bạn đặt một giá trị vào chỗ của chữ đó, hoặc khi bạn đặt một lượng từ trước nó.

Hầu như mọi định nghĩa trong toán học đều có lượng từ, và thường có hai hay ba lượng từ liền nhau. “Số $n$ là số chẵn” có nghĩa là “có một số nguyên $k$ sao cho $n = 2k$”. “Dãy $a_n$ dần tới 0” có ba lượng từ liền nhau, và N1 xây dựng toàn bộ giải tích trên những câu loại này. Để đọc một định nghĩa như vậy, để phủ định nó và để chứng minh nó, bạn phải xử lý các lượng từ cẩn thận như các phép nối của Chương 1. Chương này chỉ cho bạn cách làm. Cuối chương, bạn viết lượng từ trong Lean, nơi một chứng minh của “với mọi” là một hàm và một chứng minh của “tồn tại” là một cặp.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm tập chân lý của một vị từ trên một miền cho trước;
- đọc và viết các mệnh đề có “với mọi” và “tồn tại”, bằng lời và bằng ký hiệu;
- phủ định một mệnh đề có lượng từ bằng quy tắc đổi lượng từ, và nói phủ định đó bằng lời thường;
- xác định tính đúng sai của một mệnh đề có hai hay ba lượng từ lồng nhau, và thấy vì sao thứ tự của chúng quan trọng;
- đọc định nghĩa giới hạn như một trò chơi giữa hai người chơi;
- chứng minh có đúng một đối tượng có một tính chất, theo hai bước: sự tồn tại và tính duy nhất;
- đọc và viết các chứng minh Lean ngắn cho các mệnh đề có $\forall$ và $\exists$.

## Kiến thức cần có

Bạn cần Chương 1: mệnh đề, các phép nối, bảng chân trị, các luật De Morgan và mệnh đề phản đảo. Từ chương trình phổ thông, bạn cần các số tự nhiên, các số nguyên, các phân số và trục số. Trong sách này $\mathbb{N}$ là tập các số tự nhiên $0, 1, 2, 3, \dots$, có cả số 0, như trong Lean. Tập các số nguyên là $\mathbb{Z}$, tập các số hữu tỉ (phân số) là $\mathbb{Q}$, và tập các số thực (các điểm của trục số) là $\mathbb{R}$.
