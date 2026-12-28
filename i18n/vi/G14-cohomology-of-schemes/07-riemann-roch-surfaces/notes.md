---
title: "Ghi chú"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/notes.md
source_hash: "ad992e9b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Số Picard $\rho$ là hạng của nhóm mọi đường cong trên một mặt modulo tương đương đại số. Theo lời kể của Kleiman, Picard tìm ra số $\rho$ vào năm 1901 từ các tích phân của ông. Năm 1905, Severi về thực chất đã chứng minh rằng số này là hạng của nhóm nói trên. Néron chứng minh kết quả này trong mọi đặc số vào năm 1952 [@kleiman2005]. Các bài báo là [@severi1906] và [@neron1952].

Hodge chứng minh định lý chỉ số vào năm 1937 bằng các phương pháp giải tích [@hodge1937]. Chứng minh của Weil về giả thuyết Riemann cho đường cong dùng các phép tương ứng và được công bố đầy đủ vào năm 1948 [@weil1948b]. Milne kể lại câu chuyện về sau [@milne2015, Mục 1]. Năm 1958, Mattuck và Tate tìm ra một chứng minh ngắn của bất đẳng thức Castelnuovo-Severi bằng định lý Riemann-Roch trên tích của hai đường cong [@mattucktate1958]. Grothendieck muốn biết phương pháp của họ đi được bao xa. Ông nhận ra rằng phương pháp này cho định lý chỉ số trên mọi mặt [@grothendieck1958a]. Các chứng minh trong @sec:rrsf-index và @sec:rrsf-weil đi theo trình tự ý tưởng này.

Nakai công bố tiêu chuẩn của ông cho các bó dồi dào vào năm 1963 [@nakai1963].

## Đi tiếp từ đây

Chương 13 suy ra @thm:rrsf-noether từ định lý Hirzebruch-Riemann-Roch, một định lý đúng trong mọi số chiều. Với các đường cong có giống $1$, cận Weil là định lý Hasse, thuộc về T4. G22 phân loại các mặt phức compact, và các đường cong ngoại lệ cùng các mặt kẻ là điểm khởi đầu của công việc đó.

Hai câu hỏi về các mặt dẫn tới những công trình gần đây. Với một mặt xạ ảnh phức trơn và một $L$ dồi dào, khi nào $K + mL$ được sinh bởi các lát cắt toàn cục? Điều này đúng với mọi $m \geq 3$, theo một định lý của Reider [@openai2026fujita, Mục 1]. Giả thuyết Fujita nói rằng $m \geq n + 1$ là đủ trong số chiều $n$ trên các số phức. Một bản thảo ngày 23 tháng 9 năm 2026 tuyên bố có một chứng minh trong mọi số chiều, và bản thảo này chưa được bình duyệt [@openai2026fujita]. Tổng các bội của một đường cong phẳng phức bậc $d$ tại $r \geq 10$ điểm có thể lớn đến đâu? Với các điểm đặc biệt, tổng này có thể lớn. Giả thuyết Nagata trên các số phức nói rằng tổng này nhỏ hơn $d\sqrt{r}$ nếu các điểm tránh một hợp đếm được các tập đóng thực sự. Một bản thảo thứ hai cùng ngày tuyên bố có một chứng minh, và bản thảo này chưa được bình duyệt [@openai2026nagata].

Mathlib [@mathlib2026] có các dạng toàn phương và ký số của chúng. Trong phiên bản tháng 11 năm 2026, ta không tìm thấy các số giao trên một mặt, các phép nổ của các lược đồ, bó chính tắc của một lược đồ hay cận Weil ở đó.

## Sách khác

Hartshorne [@hartshorne1977] trình bày các mặt trong chương thứ năm của cuốn sách của ông. Beauville [@beauville1996] trình bày các mặt phức và phân loại của chúng. Dự án Stacks [@stacksproject2026] chứng minh phép co các đường cong ngoại lệ trong chương về phép giải kỳ dị của các mặt, dưới một dạng cho các lược đồ chính quy có số chiều $2$.
