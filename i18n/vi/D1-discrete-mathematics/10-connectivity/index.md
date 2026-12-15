---
title: Hành trình, đường đi và tính liên thông
source: content/D1-discrete-mathematics/10-connectivity/index.md
source_hash: "16503226"
translator: agent
reviewed_by: ""
---

Một mê cung là một đồ thị. Các đỉnh là những chỗ mà một hành lang rẽ nhánh hoặc kết thúc, và các cạnh là những hành lang nối giữa chúng. Để ra khỏi mê cung, bạn cần một đường đi từ chỗ bạn đứng tới lối ra, và đường đi ngắn nhất như vậy cho bạn biết bạn phải đi qua ít nhất bao nhiêu hành lang. Máy tính tìm đường đi này bằng một phép tìm kiếm lan ra từ điểm xuất phát, mỗi lần một bước, theo từng lớp, như một con sóng trên mặt nước.

Chương này nghiên cứu cách một đồ thị gắn kết với nhau. Chương bắt đầu với các hành trình, tức là danh sách các đỉnh mà một người lữ hành đi qua, và với các loại đặc biệt của chúng: đường đi không lặp cạnh, đường đi và chu trình. Một đồ thị là liên thông khi bạn có thể đi từ mỗi đỉnh tới mọi đỉnh khác, và mỗi đồ thị tách thành các mảnh liên thông, gọi là các thành phần liên thông của nó. Hai phép tìm kiếm tìm ra các mảnh này: tìm kiếm theo chiều rộng, cũng tìm ra các đường đi ngắn nhất, và tìm kiếm theo chiều sâu, cũng tìm ra các cạnh mà khi mất đi sẽ cắt rời đồ thị. @fig:walk-trail-path cho thấy một hành trình, một đường đi không lặp cạnh và một đường đi trong cùng một đồ thị nhỏ.

::: figure fig:walk-trail-path {fig=d1-walk-trail-path width=0.95}
Một hành trình, một đường đi không lặp cạnh và một đường đi trong cùng một đồ thị. Các số trên những cạnh tô màu là các bước dùng tới cạnh đó. Hành trình $(1, 2, 5, 2, 3)$ đi qua cạnh $25$ hai lần. Đường đi không lặp cạnh $(6, 1, 2, 3, 4, 5, 2)$ không dùng cạnh nào hai lần, nhưng nó đi qua đỉnh 2 hai lần. Đường đi $(6, 5, 4, 3)$ không lặp lại gì cả.
:::

Sau đó chương quay lại với các cây cầu ở Königsberg. Định lý Euler cho biết chính xác khi nào một đồ thị liên thông có một hành trình dùng mỗi cạnh đúng một lần, và thuật toán Hierholzer tìm ra một hành trình như vậy. Câu hỏi tương tự cho đỉnh thay cho cạnh, tức là một chu trình đi qua mỗi đỉnh đúng một lần, trông giống câu hỏi trước nhưng khó hơn nhiều: ta chưa biết phép kiểm tra nhanh nào, và định lý Dirac chỉ cho một điều kiện đủ. Chương kết thúc với một phép kiểm tra cho đồ thị hai phía: một đồ thị là hai phía khi và chỉ khi nó không có chu trình nào có độ dài lẻ.

## Mục tiêu

Sau chương này, bạn có thể:

- phân biệt hành trình, đường đi không lặp cạnh, đường đi và chu trình, và rút gọn một hành trình thành một đường đi;
- chứng minh rằng quan hệ “đi tới được” là một quan hệ tương đương, và tìm các thành phần liên thông của một đồ thị;
- chạy tìm kiếm theo chiều rộng bằng tay và bằng chương trình, và chứng minh rằng nó tìm ra các khoảng cách;
- chạy tìm kiếm theo chiều sâu, và tìm các cầu của một đồ thị;
- dùng định lý Euler để quyết định một đồ thị có đường đi Euler hay chu trình Euler hay không, và tìm một đường như vậy bằng thuật toán Hierholzer;
- chứng minh định lý Dirac, và chỉ ra rằng một đồ thị không có chu trình Hamilton trong những trường hợp đơn giản;
- chứng minh rằng một đồ thị là hai phía khi và chỉ khi nó không có chu trình lẻ, và dùng một chương trình để tìm một cách tô hai màu hoặc một chu trình lẻ.

## Kiến thức cần có

Bạn cần Chương 9: đồ thị, bậc và bổ đề bắt tay (@thm:handshake), đồ thị con, đồ thị hai phía (@def:bipartite-graph) và kiểu đồ thị của @alg:graph-type. Từ F1, bạn cần các [[equivalence-relation|quan hệ tương đương]] và các [[equivalence-class|lớp tương đương]] của chúng (F1 Chương 6), chứng minh bằng [[proof-by-contradiction|phản chứng]], và [[strong-induction|quy nạp mạnh]] (F1 Chương 7).
