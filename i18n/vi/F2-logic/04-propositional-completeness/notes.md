---
title: Ghi chú
source: content/F2-logic/04-propositional-completeness/notes.md
source_hash: "21bac361"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1921 của E. Post dùng bảng chân trị như một phương pháp, và nó chứng minh rằng các công thức chứng minh được của một hệ tiên đề cho logic mệnh đề chính là các hằng đúng [@post1921]. Cùng bài báo đó chứng minh nghĩa thứ hai của tính đầy đủ trong @exr:psc-post: không công thức nào không chứng minh được có thể được thêm vào như một luật mới mà không làm hệ sụp đổ.

Năm 1957 W. Craig đã chứng minh định lý nội suy cho logic bậc nhất [@craig1957]. @exr:psc-interpolation là trường hợp mệnh đề của nó, và @exr:psc-craig đi theo cách ông dùng nó cho các định nghĩa.

Năm 1951 N. G. de Bruijn và P. Erdős đã chứng minh rằng một đồ thị vô hạn có một phép tô $k$ màu khi mỗi đồ thị con hữu hạn của nó có một phép tô như thế [@debruijn1951]. @exr:psc-three-colors và @exr:psc-de-bruijn-erdos suy ra nó từ tính compact. Việc tô màu các bản đồ vô hạn trong @sec:psc-konig là một trường hợp của nó.

## Đi tiếp từ đây

Chương 5 mở rộng ngôn ngữ bằng các lượng từ, và Chương 6 mở rộng suy diễn tự nhiên và chứng minh tính đúng đắn của nó như trong @sec:psc-soundness. Chương 7 chứng minh tính đầy đủ của logic bậc nhất theo kế hoạch của chương này: các tập phi mâu thuẫn, các tập phi mâu thuẫn tối đại, một bổ đề chân trị, và một mô hình được đọc ra từ tập. Bước mới ở đó là thêm các nhân chứng cho các câu tồn tại. Chương 8 chứng minh tính compact cho logic bậc nhất theo cùng cách như @thm:psc-compactness, và dùng nó để dựng các mô hình có nhiều kích thước. F5 chỉ ra rằng tính suy dẫn được trong logic bậc nhất không quyết định được, nên @cor:psc-decidable không có dạng bậc nhất. F13 chứng minh tính đầy đủ cho các hệ chứng minh khác.

## Sách khác

D. van Dalen, *Logic and Structure* [@vandalen2013], chứng minh tính đầy đủ cho suy diễn tự nhiên bằng các tập phi mâu thuẫn tối đại, như trong chương này, và bàn về các mô hình Kripke cho logic trực giác. H. Enderton, *A Mathematical Introduction to Logic* [@enderton2001], chứng minh tính compact cho logic mệnh đề trước, bằng một cách dựng trực tiếp không cần hệ chứng minh nào, và chứng minh tính đầy đủ sau đó cho logic bậc nhất với một hệ Hilbert.
