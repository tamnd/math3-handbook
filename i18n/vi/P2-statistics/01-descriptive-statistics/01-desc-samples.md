---
title: Dữ liệu là một mẫu
source: content/P2-statistics/01-descriptive-statistics/01-desc-samples.md
source_hash: "5cdafabe"
translator: agent
reviewed_by: ""
---

Dữ liệu là các số $x_1, \ldots, x_n$: mười hiệu số giờ ngủ, hai trăm số đếm người chết, một nghìn khoảng thời gian chờ. Thống kê mô tả tóm tắt chúng. Suy luận thống kê, chủ đề của phần còn lại của cuốn sách, dùng chúng để nói điều gì đó về quá trình đã tạo ra chúng. Để làm việc đó, ta cần một mô hình nối các con số với xác suất.

## Mô hình

Ta coi mỗi số $x_i$ là giá trị của một biến ngẫu nhiên $X_i$. Các biến này độc lập, và mỗi biến có cùng một hàm phân phối $F$. Hàm $F$ chưa biết, và dữ liệu là thông tin duy nhất của ta về nó.

::: definition def:desc-iid-sample (Mẫu độc lập cùng phân phối)
Cho $F$ là một hàm phân phối và $n \ge 1$. Một **mẫu độc lập cùng phân phối** cỡ $n$ từ $F$ là một danh sách $X_1, \ldots, X_n$ các biến ngẫu nhiên độc lập trên cùng một không gian xác suất, mỗi biến có hàm phân phối $F$. Trong tiếng Anh, mẫu này được viết tắt là i.i.d., từ “independent and identically distributed”. Dữ liệu $x_1, \ldots, x_n$ là các giá trị $X_1(\omega), \ldots, X_n(\omega)$ tại một kết cục $\omega$.
:::

Cuốn sách giữ một quy ước cho các chữ cái. Chữ in hoa, như $X_i$ và $\overline{X}_n$, là biến ngẫu nhiên. Chữ thường, như $x_i$ và $\bar{x}$, là các số: dữ liệu, hoặc một số tóm tắt tính từ dữ liệu. Một thống kê là một hàm của mẫu, như $T = t(X_1, \ldots, X_n)$, và giá trị của nó trên dữ liệu là số $t(x_1, \ldots, x_n)$. Trung bình
$$ \overline{X}_n = \frac1n (X_1 + \cdots + X_n) $$
là [[sample-mean|trung bình mẫu]] của P1, và $\bar{x}$ là giá trị của nó trên dữ liệu.

Mô hình không nói gì về thứ tự của dữ liệu. Nếu ta hoán vị các số $x_1, \ldots, x_n$, ta được dữ liệu từ cùng mô hình với cùng xác suất. Vậy một số tóm tắt của một mẫu độc lập cùng phân phối không nên phụ thuộc vào thứ tự. Mỗi số tóm tắt của chương này là một hàm của dữ liệu đã sắp xếp.

## Tổng thể của S22

S22 mô tả một nghiên cứu với một tổng thể gồm $N$ người và một mẫu ngẫu nhiên đơn giản gồm $n$ người trong số đó. Mô hình trên chứa bức tranh này. Cho $v_1, \ldots, v_N$ là các giá trị của một biến trong tổng thể, và cho
$$ F(x) = \frac{1}{N} \cdot \#\{ j : v_j \le x \} $$
là tỉ lệ của tổng thể có giá trị không quá $x$. Nếu ta rút $n$ người lần lượt từng người một có hoàn lại, mỗi lần rút đều trên tổng thể, thì các giá trị $X_1, \ldots, X_n$ độc lập, và mỗi giá trị có hàm phân phối $F$.

Một mẫu ngẫu nhiên đơn giản rút không hoàn lại, nên các giá trị của nó không độc lập. Lần rút thứ hai không thể lặp lại người thứ nhất. Khi $N$ lớn so với $n$, sự khác biệt là nhỏ: xác suất để $n$ lần rút có hoàn lại lặp lại một người không quá $\frac{n(n - 1)}{2N}$. Với một mẫu cỡ 1000 từ một tổng thể cỡ $10^8$, xác suất này nhỏ hơn $0.005$.

Các tham số của tổng thể trở thành các số tính từ $F$. Trung bình của tổng thể là $\int x \, dF(x) = \frac1N \sum_j v_j$, và trung vị của tổng thể là $F^{-1}(\frac12)$, với [[quantile-function|hàm phân vị]] của P1. Trong mô hình, một số tóm tắt của dữ liệu ước lượng cùng số tóm tắt đó của $F$. Câu hỏi của cuốn sách này là ước lượng đó tốt đến đâu.

## Các tập dữ liệu của cuốn sách

Cuốn sách dùng dữ liệu thật, chép từ một nguồn có ghi tên, và dữ liệu mô phỏng, tạo bởi một chương trình với một hạt giống cố định. Văn bản nói rõ mỗi tập dữ liệu thuộc loại nào.

::: example ex:desc-sleep-data (Dữ liệu giấc ngủ)
Năm 1908, W. S. Gosset, người viết dưới tên Student, công bố một bảng từ một nghiên cứu về hai loại thuốc ngủ trên mười bệnh nhân [@student1908]. Với mỗi bệnh nhân, bảng cho số giờ ngủ thêm với mỗi loại thuốc, so với những đêm không dùng thuốc. Các hiệu số, thuốc thứ hai trừ thuốc thứ nhất, là
$$ 1.2, \; 2.4, \; 1.3, \; 1.3, \; 0.0, \; 1.0, \; 1.8, \; 0.8, \; 4.6, \; 1.4 . $$
Ta mô hình hóa chúng như một mẫu độc lập cùng phân phối cỡ 10 từ một $F$ chưa biết. Các bệnh nhân là những người khác nhau, nên giả thiết độc lập là hợp lý. Câu hỏi “thuốc thứ hai có tốt hơn không?” trở thành một câu hỏi về $F$: trung bình của nó có dương không? Chương 5 trả lời câu hỏi này bằng chính phương pháp của Student.
:::

::: example ex:desc-horse-kicks (Những cú đá của ngựa)
Ladislaus von Bortkiewicz đếm số binh lính kỵ binh Phổ bị ngựa đá chết, cho mỗi quân đoàn trong 10 quân đoàn, trong mỗi năm của 20 năm [@bortkiewicz1898]. Trong 109 trên 200 quân đoàn-năm không ai chết, trong 65 có một người chết, trong 22 có hai người, trong 3 có ba người, và trong 1 có bốn người. P1 dùng các số đếm này để minh họa phân phối Poisson. Ở đây chúng là một mẫu độc lập cùng phân phối cỡ 200 từ một phân phối trên $\{0, 1, 2, \ldots\}$. Trung bình là $\bar{x} = \frac{65 + 44 + 9 + 4}{200} = 0.61$.
:::

Dữ liệu mô phỏng đến từ phép biến đổi phân vị của P1 (@thm:quantile-transform). Nếu $U_1, \ldots, U_n$ độc lập và có phân phối đều trên $(0, 1)$, thì $F^{-1}(U_1), \ldots, F^{-1}(U_n)$ là một mẫu độc lập cùng phân phối từ $F$. Một bộ sinh số giả ngẫu nhiên với một hạt giống được nêu rõ cho cùng các số trong mỗi lần chạy, nên bạn đọc có thể tạo lại các hình vẽ. Với dữ liệu mô phỏng, ta biết $F$, và ta có thể thấy một số tóm tắt cách mục tiêu của nó bao xa.

## Mô hình giả định những gì

Mô hình là một giả định về dữ liệu, và nó có thể sai. Hai kiểu sai thường gặp. Các giá trị có thể phụ thuộc vào nhau, như nhiệt độ của một thành phố trong những ngày liên tiếp. Hoặc phân phối có thể thay đổi trong lúc nghiên cứu, như thời gian chạy của một vận động viên đang mệt dần.

::: pitfall pit:desc-not-iid (Dữ liệu theo thời gian hiếm khi độc lập cùng phân phối)
Một máy đóng túi, và một người kiểm tra cân một túi mỗi phút trong một giờ. 60 khối lượng trông giống một mẫu, nhưng máy bị trôi khi nó nóng lên. Khi đó các khối lượng đầu thấp hơn các khối lượng sau, và các khối lượng kề nhau gần nhau. Trung bình của 60 khối lượng vẫn mô tả được giờ đó. Nhưng các thanh sai số của các chương sau giả định tính độc lập, nên ở đây chúng quá ngắn. Hãy vẽ dữ liệu theo thứ tự thu thập trước khi bạn coi chúng là một mẫu độc lập cùng phân phối.
:::

Biểu đồ theo thứ tự là một kiểm tra đầu tiên cho mô hình. Với dữ liệu giấc ngủ, thứ tự là thứ tự của các bệnh nhân, và nó không cho thấy xu hướng nào.

::: check chk:desc-samples
1. Một lớp 30 học sinh đo chiều cao của mỗi học sinh một lần. Bạn có thể mô hình hóa 30 chiều cao như một mẫu độc lập cùng phân phối không? Từ $F$ nào?
2. Bạn rút 5 lá bài từ một bộ 52 lá và ghi giá trị của chúng. 5 giá trị đó có là một mẫu độc lập cùng phân phối không? Điều gì thay đổi nếu bạn trả mỗi lá lại trước lần rút tiếp theo?
3. Trong dữ liệu ngựa đá, tỉ lệ quân đoàn-năm không có người chết là thống kê nào? Tìm giá trị của nó.
:::
