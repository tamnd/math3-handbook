---
title: Ghi chú
source: content/N3-real-analysis/06-connectedness/notes.md
source_hash: "240d1ed2"
translator: agent
reviewed_by: ""
---

## Lịch sử

Định lý giá trị trung gian có trước khái niệm tập liên thông. Bernard Bolzano chứng minh nó năm 1817 mà không viện đến hình học [@russ1980; @oconnor2005b], và N1 kể câu chuyện đó. Tính chất của khoảng đứng sau chứng minh của ông phải chờ thêm một thế kỷ nữa mới có dạng hiện nay.

Georg Cantor đưa ra định nghĩa đầu tiên năm 1883, trong phần thứ năm của loạt bài của ông về các tập điểm [@cantor1883]. Ông gọi một tập điểm là liên thông khi hai điểm bất kỳ của nó được nối, với mỗi $\varepsilon > 0$, bởi hữu hạn điểm của tập với các bước nhỏ hơn $\varepsilon$. Đây là các ε-xích của @sec:mcon-components. Sau đó Cantor gọi một tập hoàn hảo liên thông theo nghĩa này là một continuum. Theo định nghĩa của ông, $\mathbb{Q}$ là liên thông, và @exr:mcon-epsilon-chains chỉ ra rằng định nghĩa của ông trùng với định nghĩa hiện nay chỉ với các tập compact.

Camille Jordan và Arthur Schoenflies làm việc với các tập đóng và bị chặn của mặt phẳng, nơi định nghĩa bằng xích dùng tốt [@wilder1978]. Với các tập không đóng, nó không dùng được, và định nghĩa hiện nay xuất hiện giữa năm 1905 và năm 1914. N. J. Lennes công bố nó năm 1905 và in nó năm 1911 [@lennes1911]: một tập là liên thông khi nó không phải là hợp của hai tập khác rỗng mà không tập nào chứa một điểm giới hạn của tập kia. Frigyes Riesz đưa ra một định nghĩa tương tự, và Felix Hausdorff đưa định nghĩa này vào cuốn sách năm 1914 của ông [@hausdorff1914]. Hausdorff cũng định nghĩa các thành phần liên thông của một tập là các tập con liên thông lớn nhất của nó. Raymond Wilder đã lần lại lịch sử này trong một bài báo ngắn [@wilder1978].

Các tập liên thông trở thành một chủ đề riêng với bài báo dài năm 1921 của Bronisław Knaster và Kazimierz Kuratowski [@knasterkuratowski1921]. Bài báo nghiên cứu các thành phần liên thông và các điểm cắt, và nó đưa ra một tập liên thông của mặt phẳng trở thành hoàn toàn không liên thông khi bỏ đi một điểm. Wacław Sierpiński chứng minh năm 1918 rằng một continuum không phải là hợp của đếm được các tập đóng khác rỗng rời nhau, khi có ít nhất hai tập như vậy [@sierpinski1918]. @exr:mcon-sierpinski chứng minh điều này cho $[0, 1]$.

## Đi tiếp từ đây

Chương 8 chứng minh các định lý điểm bất động bằng ánh xạ co, và so sánh chúng với điểm bất động của @ex:mcon-fixed-point, điểm bất động không cần ánh xạ co. Trong Chương 11, bất đẳng thức giá trị trung bình cho các ánh xạ giữa các không gian định chuẩn dùng được trên các tập chứa đoạn thẳng giữa hai điểm bất kỳ của chúng. Trên các tập mở liên thông, nó chỉ ra rằng một ánh xạ có đạo hàm bằng không là hằng, như trong @exr:mcon-discrete-values. Trong giải tích phức, chủ đề của N5, một miền là một tập mở liên thông của mặt phẳng. Ở đó các đường đi của @thm:mcon-open-path-connected mang các tích phân, và tính liên thông làm cho một hàm chỉnh hình triệt tiêu trên một hình tròn nhỏ thì triệt tiêu khắp nơi. Trên kệ G, tập sách về tô pô định nghĩa tính liên thông và các thành phần liên thông đường cho các không gian tô pô, và dùng nhóm cơ bản để phân biệt các không gian mà các điểm cắt không phân biệt được, chẳng hạn $\mathbb{R}^2$ và $\mathbb{R}^3$.

## Sách khác

[@rudin1976, Chapter 2] định nghĩa các tập liên thông bằng các tập tách rời, như Lennes đã làm, và chứng minh rằng các tập con liên thông của $\mathbb{R}$ là các khoảng. [@pugh2015, Chapter 2] trình bày tính liên thông và tính liên thông đường, với nhiều hình vẽ. [@tao2016b, Chapter 2] trình bày các không gian mêtric liên thông, với định lý giá trị trung gian là một hệ quả. [@searcoid2006] trình bày tính liên thông trong các không gian mêtric, với nhiều ví dụ. [@munkres2000, Chapter 3] trình bày các không gian liên thông và liên thông đường trong tô pô đại cương, với các thành phần liên thông, các thành phần liên thông đường và tính liên thông địa phương. Mathlib gọi một tập là tiền liên thông (preconnected) khi nó không có phép tách nào (`IsPreconnected`), và liên thông (connected) khi nó cũng khác rỗng (`IsConnected`). Các khoảng là các tập con tiền liên thông của $\mathbb{R}$ theo `isPreconnected_iff_ordConnected`, và định lý giá trị trung gian là `IsPreconnected.intermediate_value`. Ảnh và bao đóng là `IsPreconnected.image` và `IsConnected.closure`. Thành phần liên thông của một điểm là `connectedComponent`, và một không gian hoàn toàn không liên thông là `TotallyDisconnectedSpace`. Đường đi là `Path`, các tập liên thông đường là `IsPathConnected`, và `IsPathConnected.isConnected` và `IsOpen.isConnected_iff_isPathConnected` là @thm:mcon-path-connected và @thm:mcon-open-path-connected [@mathlib2026].
