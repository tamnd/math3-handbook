---
title: Ghi chú
source: content/D11-olympiad-combinatorics/03-monovariants/notes.md
source_hash: "4834964b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trò chơi ngũ giác là Bài 3 của kỳ thi Olympic Toán học Quốc tế lần thứ 27, tổ chức ở Warsaw năm 1986 [@imo1986]. Nó là một trong những bài toán nổi tiếng nhất về đơn biến. Nhiều lời giải đã được công bố từ đó, và hai đơn biến của chương này, tổng bình phương ở Mục 2 và tổng trên các cung ở @exr:mono-ngon, là hai đơn biến thông dụng nhất.

J. H. Conway nghĩ ra câu đố những người lính và chứng minh của nó bằng tỉ số vàng năm 1961. Câu đố lần đầu xuất hiện trên giấy in trong ấn bản thứ nhất của Winning Ways năm 1982, và ấn bản thứ hai đặt nó trong chương về trò chơi nhảy quân một người [@berlekamp2004, Chapter 23]. Trọng số $x^d$ là một ví dụ về thứ mà những người chơi trò nhảy quân gọi là hàm chùa (pagoda function): một trọng số trên bàn cờ mà không cú nhảy nào làm tăng được.

Các bài toán đồng xu còn mới. Ngân hàng Bath là Bài 5 tại kỳ thi Olympic lần thứ 60, ở Bath năm 2019 [@imo2019], và Ngân hàng Oslo là Bài 1 tại kỳ thi Olympic lần thứ 63, ở Oslo năm 2022 [@imo2022]. Mỗi thành phố chủ nhà đặt tên mình cho ngân hàng.

Trò xếp bài Bulgaria (Bulgarian solitaire) lần đầu xuất hiện trên tạp chí Nga Kvant năm 1980. H. Eriksson đặt tên cho nó. J. Brandt tìm ra mọi chu trình của nó với mọi số lá bài, và chứng minh rằng với $n = 1 + 2 + \dots + k$, chu trình duy nhất là phân hoạch cố định $k, k - 1, \dots, 1$ [@brandt1982]. M. Gardner làm trò chơi này được biết đến rộng rãi trong chuyên mục của ông trên Scientific American tháng Tám năm 1983. Ông hỏi số nước đi lớn nhất trước khi đạt tới phân hoạch cố định, và đáp số, $k^2 - k$, được chứng minh trong vài năm sau đó.

## Đi tiếp từ đây

Nguyên lý cực hạn của Chương 4 là một lập luận đơn biến đọc ngược. Thay vì chạy một quá trình cho tới khi một đại lượng ngừng giảm, ta lấy một trạng thái mà ở đó đại lượng đã nhỏ nhất, và chứng minh rằng một nước đi sẽ làm nó giảm thêm. Nhiều chứng minh của Chương 4 có thể kể theo cả hai cách. Các trò chơi của Chương 12 dùng đơn biến để chứng minh rằng một trò chơi kết thúc, đó là bước đầu tiên trước khi ta có thể nói ai thắng.

Trong khoa học máy tính, một đơn biến chứng minh một vòng lặp kết thúc được gọi là một biến thể (variant) hay một hàm xếp hạng (ranking function), và chứng minh rằng một chương trình dừng là một phần lớn của kiểm chứng chương trình. Thứ tự từ điển của Mục 4 là công cụ chuẩn cho các chương trình có vòng lặp lồng nhau. Các danh sách có độ dài cố định là bước đầu tiên hướng tới các số thứ tự của lý thuyết tập hợp. Số thứ tự chứng minh rằng một số quá trình dừng ngay cả khi không danh sách số tự nhiên nào làm được.

Trong vật lý, một đại lượng mà một hệ chỉ có thể làm giảm là một năng lượng hay một entropy, và các thế năng của Mục 3 mượn từ này. Lý thuyết đồ thị dùng cùng ý tưởng trong trò bắn chip (chip firing), nơi các chip di chuyển dọc theo các cạnh của một đồ thị và một trọng số trên các đỉnh chứng minh rằng việc bắn dừng lại.

## Sách khác

[@engel1998] có nhiều bài toán đơn biến trong chương đầu tiên, về nguyên lý bất biến. [@zeitz2017] trình bày đơn biến cùng với bất biến, ở trình độ của chương này. [@berlekamp2004] kể toàn bộ câu chuyện về những người lính của Conway, với các đội quân cho các hàng 1 tới 4.
