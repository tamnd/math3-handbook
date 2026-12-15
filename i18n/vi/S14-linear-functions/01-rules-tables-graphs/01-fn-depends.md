---
title: Một đại lượng phụ thuộc vào một đại lượng khác
source: content/S14-linear-functions/01-rules-tables-graphs/01-fn-depends.md
source_hash: "1385e8f5"
translator: agent
reviewed_by: ""
---

Nhiều đại lượng trong đời sống phụ thuộc vào những đại lượng khác. Tiền thuê xe đạp phụ thuộc vào số giờ. Chiều cao của một cây nến đang cháy phụ thuộc vào thời gian kể từ lúc bạn thắp nó. Diện tích của một hình vuông phụ thuộc vào độ dài cạnh của nó. Nhiệt độ ngoài trời phụ thuộc vào giờ trong ngày. Trong mỗi trường hợp, khi bạn biết đại lượng thứ nhất, bạn biết đại lượng thứ hai.

## Đầu vào và đầu ra

Trong mỗi ví dụ có hai đại lượng với hai vai trò khác nhau. Ta chọn đại lượng thứ nhất một cách tự do: số giờ, thời gian, cạnh. Đại lượng thứ hai suy ra từ đại lượng thứ nhất theo một quy tắc. Ta đặt tên cho hai đại lượng này.

::: definition def:fn-input (Đầu vào và đầu ra) {lean="none: school names for the two quantities of a rule; in Mathlib a function f has an argument x and a value f x"}
Một quy tắc nhận một số và trả lại một số. Số đi vào quy tắc là **đầu vào**. Số đi ra là **đầu ra**. Một quy tắc phải cho đúng một đầu ra với mỗi đầu vào mà nó nhận.
:::

Một quy tắc có tính chất này là một [[function-machine>|hàm số]]. S17 đưa ra định nghĩa đầy đủ, với các tập hợp đầu vào và đầu ra thuộc loại bất kỳ. Trong cuốn sách này, đầu vào và đầu ra là các số, và ta dùng các từ “quy tắc” và “hàm số” cho cùng một điều.

Với việc thuê xe đạp, đầu vào là số giờ và đầu ra là số tiền. Với cây nến, đầu vào là thời gian và đầu ra là chiều cao. Với hình vuông, đầu vào là cạnh và đầu ra là diện tích. Đầu ra phụ thuộc vào đầu vào. Đầu vào không phụ thuộc vào đầu ra: ta chọn nó.

## Bốn cách nhìn một quy tắc

Ta có thể mô tả một quy tắc theo bốn cách. @fig:fn-three-views cho thấy ba cách trong số đó với việc thuê xe đạp.

1. Bằng lời: “số tiền là 4 cho mỗi giờ, và thêm 6 lúc bắt đầu”.
2. Bằng một công thức có chữ: $c = 4h + 6$, trong đó $h$ là số giờ và $c$ là số tiền.
3. Bằng một bảng: một hàng các đầu vào, và dưới mỗi đầu vào là đầu ra của nó.
4. Bằng một đồ thị: mỗi đầu vào và đầu ra của nó tạo thành một điểm $(h, c)$ trên mặt phẳng tọa độ.

::: figure fig:fn-three-views {fig=s14-fn-three-views width=1}
Việc thuê xe đạp theo ba cách nhìn. Bên trái: quy tắc bằng lời. Ở giữa: một bảng số giờ $h$ và số tiền $c$. Bên phải: đồ thị, với một điểm $(h, c)$ cho mỗi cột của bảng.
:::

Mỗi cách nhìn có điểm mạnh riêng. Lời nói kể câu chuyện. Công thức ngắn gọn và cho đầu ra với mọi đầu vào. Bảng cho ngay một số đầu ra, không cần tính. Đồ thị cho thấy hình dạng của quy tắc chỉ trong một cái nhìn: ở đây các điểm đi lên từ trái sang phải, nên thuê xe lâu hơn thì tốn tiền hơn.

Các chữ trong công thức là các [[variable|biến]], như trong S11. Chữ của đầu vào thường là $x$, và chữ của đầu ra thường là $y$. Trong các câu chuyện, ta chọn những chữ gợi nhớ đến các đại lượng, như $h$ cho số giờ và $c$ cho số tiền. Công thức $c = 4h + 6$ là một phương trình có hai biến. Với mỗi giá trị của $h$, nó cho đúng một giá trị của $c$.

::: example ex:fn-four-views (Bốn cách nhìn cây nến)
Một cây nến cao 20 cm khi bạn thắp nó. Mỗi giờ nó cháy ngắn đi 2 cm.

1. Bằng lời: “chiều cao là 20 cm, bớt đi 2 cm cho mỗi giờ”.
2. Công thức: $y = 20 - 2t$, trong đó $t$ là thời gian tính bằng giờ và $y$ là chiều cao tính bằng xen-ti-mét.
3. Bảng: với $t = 0, 1, 2, 3, 4$, các chiều cao là 20, 18, 16, 14 và 12 cm.
4. Đồ thị: các điểm $(0, 20)$, $(1, 18)$, $(2, 16)$, $(3, 14)$ và $(4, 12)$. Chúng đi xuống từ trái sang phải, vì cây nến ngắn dần.

Sau 10 giờ, chiều cao là $20 - 2 \times 10 = 0$. Cây nến đã cháy hết. Vậy quy tắc nhận các thời gian từ 0 đến 10 giờ, và không nhận thời gian nào khác.
:::

Dòng cuối của ví dụ là quan trọng. Một quy tắc từ một câu chuyện thường chỉ nhận một số đầu vào. Cửa hàng xe đạp không cho thuê trong $-3$ giờ, và một cây nến không cháy được 12 giờ nếu nó đã hết sau 10 giờ.

## Mỗi đầu vào có một đầu ra

Điều kiện “đúng một đầu ra với mỗi đầu vào” là cốt lõi của một quy tắc. Một sơ đồ mũi tên cho thấy rõ điều này. Hãy đặt các đầu vào trong một hình bầu dục và các đầu ra trong một hình bầu dục khác, rồi vẽ một mũi tên từ mỗi đầu vào đến đầu ra của nó. @fig:fn-arrows cho thấy hai sơ đồ mũi tên.

::: figure fig:fn-arrows {fig=s14-fn-arrows width=0.9}
Hai sơ đồ mũi tên. (a) Quy tắc “bình phương đầu vào”: mỗi đầu vào có đúng một mũi tên. Các đầu vào $-2$ và 2 có chung đầu ra 4. (b) “Một số có bình phương bằng đầu vào”: đầu vào 4 có hai mũi tên, đến 2 và đến $-2$ (nét đứt). Đây không phải là một quy tắc có một đầu ra với mỗi đầu vào.
:::

Trong hình (a), từ mỗi đầu vào có đúng một mũi tên đi ra, nên “bình phương đầu vào” là một quy tắc. Hai mũi tên cùng đến đầu ra 4, vì $(-2)^{2} = 4$ và $2^{2} = 4$. Điều đó được phép. Điều kiện nói về các đầu vào: không đầu vào nào được có hai đầu ra. Một đầu ra có thể đến từ nhiều đầu vào.

Trong hình (b), ta tìm một số có bình phương bằng đầu vào. Với đầu vào 4, cả 2 và $-2$ đều có bình phương bằng 4. Vậy đầu vào 4 có hai mũi tên. Lời mô tả không cho ta biết phải lấy đầu ra nào. Đó không phải là một quy tắc theo nghĩa của ta.

::: proposition prop:fn-two-outputs (Một bảng có hai đầu ra cho một đầu vào)
Giả sử một bảng có hai cột với cùng một đầu vào và hai đầu ra khác nhau. Khi đó không có quy tắc nào có một đầu ra với mỗi đầu vào cho ra bảng này.
:::

::: proof
Giả sử có một quy tắc cho ra bảng. Quy tắc đó cho đúng một đầu ra với đầu vào của hai cột. Cả hai cột đều ghi đầu ra của quy tắc với đầu vào đó, nên hai đầu ra là cùng một số. Nhưng hai đầu ra khác nhau. Điều này không thể xảy ra, nên không có quy tắc nào cho ra bảng.
:::

::: example ex:fn-tables (Có phải quy tắc không?)
1. Bảng của việc thuê xe đạp, với các đầu vào 1, 2, 3, 4 và 5 và các đầu ra 10, 14, 18, 22 và 26, đến từ quy tắc $c = 4h + 6$.
2. Một lớp ghi tháng sinh của mỗi học sinh. Đầu vào là một học sinh, và đầu ra là một tháng. Mỗi học sinh có một tháng sinh, nên đây là một quy tắc. Nhiều học sinh có chung một tháng sinh, và điều đó được phép.
3. Một bảng nhiệt độ lúc giữa trưa trong năm ngày có các đầu ra 21, 23, 23, 19 và 22 °C. Hai ngày có cùng nhiệt độ. Điều đó cũng được phép.
:::

::: example ex:fn-not-rule (Một phản ví dụ)
Leo đo chiều cao của các học sinh trong lớp, tính bằng xen-ti-mét, và viết một bảng với chiều cao là đầu vào và tuổi là đầu ra. Hai học sinh cao 152 cm. Một bạn 13 tuổi và bạn kia 14 tuổi. Vậy đầu vào 152 có các đầu ra 13 và 14. Theo @prop:fn-two-outputs, tuổi không phải là một quy tắc của chiều cao. Chiều cao không quyết định tuổi.
:::

## Một cách kiểm tra một quy tắc

::: example ex:fn-method-check (Bảng này có phải một quy tắc không?)
Bảng của Mai có các đầu vào 2, 5, 2, 7 và 5 và các đầu ra 9, 18, 9, 24 và 17. Có quy tắc nào có một đầu ra với mỗi đầu vào cho ra bảng này không?

Bước 1. Tìm các đầu vào xuất hiện nhiều hơn một lần. Đầu vào 2 xuất hiện hai lần, và đầu vào 5 xuất hiện hai lần.

Bước 2. So sánh các đầu ra của mỗi đầu vào lặp lại. Với đầu vào 2, các đầu ra là 9 và 9. Chúng bằng nhau, nên không có vấn đề gì.

Bước 3. Với đầu vào 5, các đầu ra là 18 và 17. Chúng khác nhau.

Bước 4. Theo @prop:fn-two-outputs, không có quy tắc nào cho ra bảng này. Mai nên kiểm tra lại các số đo của bạn ấy với đầu vào 5.
:::

Nếu không có đầu vào nào lặp lại, hoặc mỗi đầu vào lặp lại luôn có cùng một đầu ra, thì bảng không vi phạm điều kiện. Có một quy tắc cho ra bảng đó: chính cái bảng, đọc từng cột một. Một bảng có mọi đầu vào khác nhau luôn là một quy tắc. Câu hỏi ở các mục sau là quy tắc đó có một công thức ngắn gọn hay không.

::: pitfall pit:fn-same-output (Hai đầu vào có chung một đầu ra là được phép)
Một số người học nghĩ rằng một quy tắc không được cho cùng một đầu ra với hai đầu vào. Họ nói rằng “bình phương đầu vào” không phải là một quy tắc, vì $-3$ và 3 đều cho 9. Điều này sai. Điều kiện là một đầu ra với mỗi đầu vào. Hai đầu vào có thể có chung một đầu ra, như nhiều học sinh có chung một tháng sinh. Hãy kiểm tra các mũi tên đi ra từ mỗi đầu vào. Đừng đếm các mũi tên đi đến một đầu ra.
:::

::: check chk:fn-depends
1. Một thợ sửa ống nước lấy 30 cho một lần đến nhà và 20 cho mỗi giờ làm việc. Hãy gọi tên đầu vào và đầu ra, và viết quy tắc thành một công thức.
2. Một bảng có các đầu vào 1, 2, 3, 1 và các đầu ra 5, 7, 9, 6. Có quy tắc nào cho ra bảng này không? Hãy nói vì sao.
3. Năm người trong một gia đình dùng chung một số điện thoại bàn. “Số điện thoại bàn của một người” có phải là một quy tắc có một đầu ra với mỗi đầu vào không? “Người có số điện thoại bàn này” có phải là một quy tắc như vậy không?
4. Viết quy tắc của cây nến $y = 20 - 2t$ bằng lời, và cho các đầu ra với $t = 5$ và $t = 7.5$.
:::
