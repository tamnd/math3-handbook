---
title: "Lấy mẫu quan trọng"
source: content/C13-monte-carlo-methods/04-importance-sampling/index.md
source_hash: "86e99319"
translator: agent
reviewed_by: ""
---

Monte Carlo thô dùng phần lớn các lần rút của nó ở những nơi hàm dưới dấu tích phân nhỏ. Lấy mẫu quan trọng rút các mẫu từ một phân phối khác, phân phối này đặt các điểm vào những nơi có ý nghĩa, rồi hiệu chỉnh trung bình bằng một trọng số. Trọng số có thể làm cho giá trị ước lượng chính xác, hoặc có thể làm cho phương sai vô hạn. Chương này chứng minh khi nào phương pháp có ích và nó cần bao nhiêu mẫu. Chương này cũng chỉ ra cách xây dựng các phân phối đề xuất cho biến cố hiếm sao cho sai số tương đối vẫn bị chặn.

::: figure fig:imps-opening {fig=c13-imps-opening width=0.85}
Mật độ chuẩn tắc $\varphi$ và mật độ dịch chuyển $\varphi(x - 5)$, với mật độ trên thang lôgarit. Phần đuôi $x > 5$ được tô bóng. Phần đuôi mang khối lượng $2.9 \cdot 10^{-7}$ dưới $\varphi$ và khối lượng $0.5$ dưới mật độ dịch chuyển. Trọng số $w = \varphi(x)/\varphi(x - 5)$ là khoảng cách theo chiều dọc giữa hai đường cong trên thang lôgarit.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- viết ước lượng lấy mẫu quan trọng và phương sai của nó, và tìm phân phối đề xuất có phương sai 0 khi $f \ge 0$;
- dùng ước lượng tự chuẩn hóa khi chỉ biết $\pi$ sai khác một hằng số, và nêu phân phối giới hạn và độ chệch của nó;
- tìm cỡ mẫu $e^L$ của Chatterjee và Diaconis từ entropy tương đối, và tính cỡ mẫu hiệu dụng và giới hạn của nó;
- chứng minh rằng phép nghiêng mũ có hiệu quả lôgarit cho đuôi của một tổng, và rằng ước lượng Siegmund có sai số tương đối bị chặn;
- chặn các trọng số bằng một hỗn hợp phòng vệ (defensive mixture), và kết hợp nhiều phân phối đề xuất bằng quy tắc kinh nghiệm cân bằng (balance heuristic).

## Kiến thức cần có

Từ Chương 1 bạn cần ước lượng thô (@prop:mcin-consistency), khoảng của @thm:mcin-clt-interval và chi phí của một biến cố hiếm (@sec:mcin-cost). Từ P1 bạn cần [[monte-carlo-estimator|ước lượng Monte Carlo]] (@def:monte-carlo-estimator) và [[normal-distribution|phân phối chuẩn]]. Từ N6 bạn cần [[radon-nikodym-derivative|đạo hàm Radon-Nikodym]] (@thm:radn-radon-nikodym). Từ P3 bạn cần luật mạnh số lớn (@prop:slaw-iid-truncation), định lý giới hạn trung tâm (@thm:chf-clt) và [[slutsky-lemma|bổ đề Slutsky]] (@thm:wconv-slutsky). Các Mục 4.4 đến 4.7 dùng [[relative-entropy|entropy tương đối]] (@def:ldev-relative-entropy), [[exponential-tilting|phép nghiêng mũ]] (@def:ldev-tilted), [[cramer-theorem|định lý Cramér]] (@thm:ldev-cramer) và [[optional-stopping-theorem|định lý dừng tùy chọn]] (@thm:mart-optional-stopping).
