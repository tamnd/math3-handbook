---
title: "Nhìn vào dữ liệu"
source: content/C5-data-analysis/01-data-as-matrices/07-dmx-plots.md
source_hash: "206de566"
translator: agent
reviewed_by: ""
---

Trước khi khớp một mô hình, ta nhìn vào dữ liệu. Một biểu đồ cho thấy các cụm, các điểm ngoại lai, các đường cong và các lỗi mã hóa mà một con số tóm tắt che giấu. J. W. Tukey đã biến việc nhìn này thành một phương pháp riêng, phân tích dữ liệu khám phá [@tukey1977]. Một màn hình có hai chiều, nên mỗi biểu đồ của một bảng có $p > 2$ cột chỉ cho thấy một phần của bảng. Mục này đưa ra ba biểu đồ cho thấy nhiều hơn một cặp cột cùng một lúc.

## Ma trận biểu đồ phân tán

Một [[scatter-plot|biểu đồ phân tán]] cho thấy hai cột. Ma trận biểu đồ phân tán cho thấy cả $p(p - 1)/2$ cặp, trong một lưới $p \times p$ mà ô ở hàng $j$ và cột $k$ vẽ cột $k$ theo chiều ngang và cột $j$ theo chiều dọc. @fig:dmx-scatter-matrix cho thấy bốn số đo của chim cánh cụt.

::: figure fig:dmx-scatter-matrix {fig=c5-dmx-scatter-matrix width=0.95}
Ma trận biểu đồ phân tán của bốn số đo của 342 con chim cánh cụt, với chim Adelie là các chấm, chim Chinstrap là các tam giác và chim Gentoo là các hình vuông. Bên dưới đường chéo, mỗi ô vẽ hai biến, mỗi biến được co giãn theo miền giá trị của nó. Đường chéo ghi tên các biến cùng miền giá trị của chúng, và bên trên đường chéo mỗi ô cho hệ số tương quan mẫu của cặp biến.
:::

Ô của chiều dài mỏ và độ sâu mỏ chứa một điều bất ngờ. Trên mọi con chim, hệ số tương quan là $-0.235$, nên mỏ dài hơn có vẻ nông hơn. Trong từng loài, nó lại dương: 0.391 với Adelie, 0.654 với Chinstrap và 0.643 với Gentoo. Chim cánh cụt Gentoo có mỏ dài và nông, và chúng kéo hệ số tương quan chung xuống dưới 0. Một hệ số tương quan trên một hỗn hợp các nhóm có thể ngược dấu với hệ số tương quan bên trong mọi nhóm. Đây là [nghịch lý Simpson]{.idx}, và cách chữa là nhìn vào các nhóm. Độ sâu mỏ và khối lượng cơ thể cho thấy cùng hiệu ứng, với $-0.472$ trên toàn bộ và 0.576, 0.604 và 0.719 trong từng loài.

## Biểu đồ tọa độ song song

Một ma trận biểu đồ phân tán cần $p^2$ ô và chỉ cho thấy các cặp. Một biểu đồ tọa độ song song vẽ $p$ trục thẳng đứng cạnh nhau, mỗi trục cho một cột, mỗi trục được co giãn từ giá trị nhỏ nhất đến giá trị lớn nhất. Một đối tượng trở thành một đường gấp khúc cắt trục $j$ ở độ cao $x_{ij}$. @fig:dmx-parallel cho thấy 150 bông hoa diên vĩ của Fisher [@fisher1936].

::: figure fig:dmx-parallel {fig=c5-dmx-parallel width=0.85}
Biểu đồ tọa độ song song của 150 bông hoa diên vĩ, với chiều dài đài hoa, chiều rộng đài hoa, chiều dài cánh hoa và chiều rộng cánh hoa trên bốn trục. Mỗi bông hoa là một đường gấp khúc, nét liền cho setosa, nét đứt cho versicolor và nét chấm cho virginica. Trên hai trục cánh hoa, các đường của setosa nằm tách khỏi các đường khác.
:::

Biểu đồ cho thấy cánh hoa tách được các bông setosa: chiều dài cánh hoa của chúng chỉ đến 1.9 cm, còn của hai loài kia bắt đầu từ 3.0 cm. Hai cột có hệ số tương quan dương cho các đường chạy gần như song song giữa hai trục của chúng, như chiều dài và chiều rộng cánh hoa, với $r = 0.963$. Một hệ số tương quan âm cho các đường cắt nhau giữa hai trục. Thứ tự các trục là quan trọng, vì chỉ các trục kề nhau mới so sánh được, và khi có nhiều đối tượng, các đường hòa vào nhau thành một dải mực. Biểu đồ hoạt động tốt nhất với vài chục cột và vài trăm đối tượng.

## Bản đồ nhiệt của một ma trận tương quan

Với 11 cột trở lên, ngay cả các cặp cũng quá nhiều để vẽ. Một bản đồ nhiệt của $R$ thể hiện mỗi $r_{jk}$ bằng màu của một ô. @fig:dmx-correlation cho thấy 11 số đo hóa học của 1599 loại rượu vang đỏ của Cortez và các đồng nghiệp [@cortez2009].

::: figure fig:dmx-correlation {fig=c5-dmx-correlation width=0.95}
Ma trận tương quan mẫu của 11 số đo của các loại rượu vang đỏ dưới dạng một bản đồ nhiệt. Một màu đánh dấu các hệ số tương quan dương và màu kia đánh dấu các hệ số tương quan âm, và độ đậm của màu tăng theo $\lvert r_{jk} \rvert$. Các ô có $\lvert r_{jk} \rvert > 0.5$ ghi giá trị của chúng.
:::

Sáu cặp có $\lvert r \rvert > 0.5$. Độ axit cố định tương quan thuận với axit citric (0.672) và khối lượng riêng (0.668), và tương quan nghịch với pH ($-0.683$), đúng như hóa học dự đoán, vì nhiều axit hơn nghĩa là pH thấp hơn. Lưu huỳnh đioxit tự do và lưu huỳnh đioxit toàn phần tương quan ở mức 0.668, vì lượng thứ hai chứa lượng thứ nhất. Nồng độ cồn và khối lượng riêng có $-0.496$, vì cồn nhẹ hơn nước. Những cột tương quan như thế làm các hệ số bình phương tối thiểu không ổn định, và Chương 4 bắt đầu từ ma trận này.

## Một biểu đồ là một phép chiếu

Mỗi ô của một ma trận biểu đồ phân tán là một phép chiếu $n$ điểm của $\mathbb{R}^p$ lên một mặt phẳng tọa độ. Một phép chiếu đưa những điểm phân biệt về cùng một chỗ, và hai đối tượng cách xa nhau trong $\mathbb{R}^p$ có thể chồng lên nhau trong mọi ô. Các cụm có thể ẩn đi theo cách này. Không mặt phẳng nào cho thấy mọi thứ khi $p > 2$, nhưng có những mặt phẳng cho thấy nhiều hơn những mặt phẳng khác. Chương 3 chọn mặt phẳng giữ được nhiều phương sai nhất, tức không gian sinh bởi hai hướng chính đầu tiên (@thm:best-subspace). @sec:dmx-scaling đã chỉ ra rằng câu trả lời của nó phụ thuộc vào cách co giãn các cột.

Chương này đã bỏ qua nhiều điều. Cuốn sách của Tukey đưa ra biểu đồ thân và lá, biểu đồ hộp và nhiều cách biểu diễn lại một cột. Các ước lượng vững của cả một ma trận hiệp phương sai, như định thức hiệp phương sai nhỏ nhất, bảo vệ khoảng cách Mahalanobis trước các điểm ngoại lai. Điền khuyết bội điền mỗi lỗ hổng nhiều lần và nhờ đó tính đến độ bất định của giá trị điền. Dữ liệu đến dưới dạng một đồ thị, như câu lạc bộ karate, cần những công cụ khác, và Chương 9 đưa ra chúng.

::: check chk:dmx-plots
1. Một ma trận biểu đồ phân tán của 6 cột có bao nhiêu ô bên dưới đường chéo?
2. Trong một biểu đồ tọa độ song song, hai cột có hệ số tương quan $-1$. Các đường giữa hai trục của chúng trông như thế nào?
3. Hai nhóm điểm tách biệt rõ trong $\mathbb{R}^3$ có thể chồng lên nhau trong cả ba mặt phẳng tọa độ không? Hãy nêu một ví dụ.
:::
