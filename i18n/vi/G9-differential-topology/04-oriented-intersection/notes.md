---
title: "Ghi chú"
source: content/G9-differential-topology/04-oriented-intersection/notes.md
source_hash: "11538a92"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1885 Poincaré đếm các điểm kỳ dị của một trường hướng trên một mặt đóng có giống $p$. Số điểm nút và tiêu điểm trừ đi số điểm yên ngựa là $2 - 2p$ [@poincare1885]. Theo cách nói của chương này, đó là các chỉ số $1$ và $-1$. Brouwer định nghĩa bậc của một ánh xạ giữa các đa tạp có số chiều bất kỳ [@brouwer1911]. Hopf dùng nó trong hai bài báo nằm liền nhau trong cùng một tập của tạp chí *Mathematische Annalen*. Bài thứ nhất phân loại các ánh xạ từ một đa tạp đóng có định hướng vào mặt cầu bằng bậc [@hopf1927c]. Bài thứ hai chứng minh định lý về các trường vectơ trong mọi số chiều [@hopf1927]. Lefschetz đếm các giao của các chu trình, và bằng cách đó đếm các điểm bất động của một ánh xạ, vào năm 1926 [@lefschetz1926].

Tích phân @eq:oint-gauss ra đời trước tất cả những điều này. Gauss viết nó vào một ghi chép đề ngày 22 tháng 1 năm 1833. Ghi chép này được công bố sau khi ông mất, trong tập thứ năm của bộ tác phẩm toàn tập của ông [@gauss1867]. Ở đó ông gọi việc đếm xem hai đường cong đóng quấn quanh nhau bao nhiêu lần là một nhiệm vụ chính ở ranh giới giữa hình học vị trí và hình học độ lớn.

Công thức trong @exr:oint-calugareanu là của Călugăreanu [@calugareanu1961]. Fuller [@fuller1971] đặt tên cho độ vặn và cho nó ý nghĩa của một giá trị trung bình. Đó là trung bình, lấy theo mọi hướng, của tổng các dấu của những điểm tự bắt chéo mà ta thấy từ hướng đó. Ông nghĩ đến các phân tử DNA khép kín, có hai mạch tạo thành một dải băng.

## Đi tiếp từ đây

Một bài tập của Chương 5 xét định lý Poincaré-Hopf cho một đa tạp có biên và một trường hướng ra ngoài trên biên. Chương 6 tìm các hàm có gradient với ít không điểm, và Chương 7 khử hai không điểm trái dấu bằng cách thay đổi hàm. Chương 8 thay các điểm trong @thm:oint-hopf-degree bằng các đa tạp con cùng với một khung của phân thớ pháp, và điều này cho mọi lớp đồng luân của các ánh xạ vào một mặt cầu. Mục 8.4 so sánh bất biến Hopf của G5 với một số móc nối. Chương 9 loại bỏ hai giao điểm trái dấu bằng một phép đẳng luân của một đa tạp con, và việc này đòi hỏi nhiều hơn một đồng luân.

Chứng minh của @thm:oint-lefschetz-count dùng một đa tạp. Kết quả @thm:lef-lefschetz đúng với các đa diện compact nhưng chỉ cho sự tồn tại của một điểm bất động. G11 trở lại với số Euler: ở đó nó là tích phân của một dạng được dựng từ độ cong của phân thớ. Với một mặt, đây là định lý Gauss-Bonnet của G3. F3 trình bày số vòng quấn trong mặt phẳng bằng các tích phân phức. Còn @alg:oint-planar-index của chúng tôi đếm các không điểm, kể cả bội, của một đa thức phức trong một hình chữ nhật, và chỉ dùng phép tính chính xác với các phân số.

Mathlib [@mathlib2026] có tích phân trên đường tròn trong @exr:oint-lean-index, nhưng không có tính hoành của một ánh xạ với một đa tạp con, không có số giao, không có bậc của ánh xạ giữa các đa tạp và không có định lý Poincaré-Hopf.

## Sách khác

Guillemin và Pollack [@guillemin1974, Chương 3] định nghĩa số giao định hướng theo cùng cách này, với cùng quy tắc cho nghịch ảnh, và dẫn đến các định lý của Lefschetz, Poincaré và Hopf. Milnor [@milnor1965, Mục 5 đến 7] là con đường ngắn nhất đến bậc và đến các không điểm của một trường. Bott và Tu [@bott1982, Mục 6 và 11] trình bày phần dùng các dạng vi phân và đi tiếp đến lớp Euler của một phân thớ.
