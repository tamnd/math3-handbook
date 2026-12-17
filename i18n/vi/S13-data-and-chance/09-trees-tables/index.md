---
title: "Sơ đồ cây và bảng: hai giai đoạn"
source: content/S13-data-and-chance/09-trees-tables/index.md
source_hash: "e83f340a"
translator: agent
reviewed_by: ""
---

Ở hội chợ của trường, Mai tung một đồng xu rồi quay một vòng quay có ba phần bằng nhau: đỏ, xanh lam và xanh lá. Bạn ấy thắng một phần quà khi được mặt ngửa và màu đỏ. Leo nói: “Phải xảy ra hai điều, mặt ngửa với xác suất $\tfrac{1}{2}$ và màu đỏ với xác suất $\tfrac{1}{3}$. Vậy xác suất là $\tfrac{1}{2} + \tfrac{1}{3} = \tfrac{5}{6}$.” Điều đó không thể đúng: một phần quà cần hai điều thì khó thắng hơn một phần quà chỉ cần một điều. @fig:tre-opening liệt kê tất cả các kết quả theo hai cách.

::: figure fig:tre-opening {fig=s13-tre-opening width=0.95}
Một đồng xu (H hoặc T) và một vòng quay (R, B hoặc G). (a) Một bảng có một ô cho mỗi kết quả. (b) Một sơ đồ cây có một đường đi cho mỗi kết quả. Cả hai đều cho thấy cùng sáu kết quả.
:::

Có sáu kết quả đồng khả năng, và chỉ HR thắng, nên xác suất là $\tfrac{1}{6}$. Chú ý rằng $\tfrac{1}{6} = \tfrac{1}{2} \times \tfrac{1}{3}$: các xác suất nhân với nhau, chúng không cộng lại. Trong chương này, ta liệt kê các kết quả của hai và ba giai đoạn bằng bảng và sơ đồ cây. Ta chứng minh quy tắc nhân để đếm các kết quả, và ta kiểm tra một xác suất của ba giai đoạn bằng một thực nghiệm.

::: note {for=teachers}
Chương này nói về các phép thử gồm nhiều giai đoạn. Mục thứ nhất lập bảng kết quả cho hai giai đoạn, và dùng nó cho hai con xúc xắc và cho các vòng quay. Mục thứ hai vẽ sơ đồ cây, cách này dùng được cả khi giai đoạn thứ hai phụ thuộc vào giai đoạn thứ nhất, như khi ta lấy hai thẻ từ một túi không hoàn lại. Mục thứ ba chứng minh quy tắc nhân để đếm các kết quả và, với các cặp đồng khả năng, phép nhân các xác suất. Mục cuối mở rộng quy tắc cho ba giai đoạn và kiểm tra các xác suất của ba đồng xu bằng thực nghiệm của cả lớp; phép kiểm tra này là kỹ năng cột mốc của chương. Các lỗi hay gặp là cộng các xác suất lẽ ra phải nhân, và đếm hai cặp (1, 2) và (2, 1) là một kết quả. Học sinh cũng quên rằng một thẻ đã lấy ra thì không còn trong túi, và coi 0, 1, 2 và 3 mặt ngửa là đồng khả năng.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- liệt kê các kết quả của một phép thử hai giai đoạn trong một bảng, và tìm các xác suất từ bảng đó;
- vẽ một sơ đồ cây cho hai hoặc ba giai đoạn, có hoàn lại và không hoàn lại;
- đếm các kết quả của các giai đoạn bằng quy tắc nhân, và nhân các xác suất của các giai đoạn đồng khả năng;
- tìm các xác suất của số mặt ngửa khi tung ba đồng xu;
- kiểm tra một xác suất tìm từ sơ đồ cây bằng các tần số tương đối của một thực nghiệm.

## Trước khi bắt đầu

Từ Chương 7, bạn cần [[probability-of-event|xác suất]] với [[equally-likely-outcomes|các kết quả đồng khả năng]], [[complementary-event|biến cố đối]] và 36 cặp của hai con xúc xắc. Từ Chương 8, bạn cần [[relative-frequency|tần số tương đối]], một [[experimental-probability|xác suất thực nghiệm]] và một [[simulation|mô phỏng]] bằng các chữ số ngẫu nhiên. Từ S5, bạn cần nhân các phân số.
