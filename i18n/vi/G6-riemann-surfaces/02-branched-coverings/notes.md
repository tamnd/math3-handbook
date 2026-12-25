---
title: Ghi chú
source: content/G6-riemann-surfaces/02-branched-coverings/notes.md
source_hash: "b68b71e5"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1857 của Riemann về các hàm Abel [@riemann1857] đã hình dung một hàm đại số như một mặt trải trên mặt phẳng, với các lá được nối dọc các vết cắt tại các điểm rẽ nhánh. Ông đếm giống của một mặt như vậy từ sự rẽ nhánh của nó, đó là phép đếm mà Mục 2.4 chứng minh. Năm 1850, Puiseux đã nghiên cứu các nhánh của một hàm đại số gần một điểm tới hạn [@puiseux1850], với các chuỗi lũy thừa mũ phân số của @eq:brc-puiseux và các chu trình của các nghiệm quanh mỗi điểm.

Hurwitz làm cho phép đếm trở nên chặt chẽ vào năm 1891 [@hurwitz1891a]. Ông mô tả một mặt nằm trên mặt cầu với các điểm rẽ nhánh cho trước bằng các hoán vị của các lá của nó quanh các điểm đó, và đếm các mặt thuộc mỗi kiểu. Đây là dạng của định lý tồn tại được phát biểu sau @thm:brc-existence. Năm 1893, ông chứng minh rằng một mặt giống $g \ge 2$ có nhiều nhất $84 (g - 1)$ tự đẳng cấu [@hurwitz1893]. Klein đã tìm ra đường bậc bốn của Mục 2.7 cùng $168$ phép đối xứng của nó vào năm 1879 [@klein1879], trong một nghiên cứu về phép biến đổi cấp $7$ của các hàm eliptic. Fricke tìm ra một mặt thứ hai đạt cận đó, có giống $7$ với $504$ tự đẳng cấu [@fricke1899]. Năm 1961, Macbeath chứng minh rằng cận đó đạt được với vô hạn giống [@macbeath1961], và năm 1965 ông nghiên cứu mặt giống $7$ [@macbeath1965]. Các bài viết trong tập sách của Levy về đường bậc bốn Klein [@levy1999] kể lại câu chuyện của nó, và Elkies [@elkies1999] trình bày số học của nó.

## Đi tiếp từ đây

Chương 3 đặt các dạng vi phân lên một mặt, và dùng công thức Riemann-Hurwitz để chứng tỏ rằng số không điểm trừ số cực điểm của một vi phân phân hình bằng $2g - 2$. Chương 8 chứng minh rằng mỗi mặt Riemann compact là mặt của một hàm đại số, điều này hoàn tất định lý tồn tại của Mục 2.6. Chương 10 lát đường bậc bốn Klein bằng các hình bảy cạnh, và nhóm $168$ tự đẳng cấu của nó xuất hiện trở lại như một thương của nhóm tam giác $(2, 3, 7)$.

Trong Mathlib [@mathlib2026], một ánh xạ phủ là `IsCoveringMap`. Hàm mũ $\mathbb{C} \to \mathbb{C} \setminus \{ 0 \}$ là một ánh xạ phủ theo `Complex.isCoveringMap_exp`. Phép nâng đường đi là `IsCoveringMap.liftPath`, và tác động của các lớp đường đi trên một thớ, tức là đơn đạo của @def:brc-monodromy, là `IsCoveringMap.monodromy`. Phủ rẽ nhánh, bậc của chúng và công thức Riemann-Hurwitz chưa có trong Mathlib.

## Sách khác

Ahlfors [@ahlfors1979, Chapter 8] dựng mặt của một hàm đại số từ các mầm và phép thác triển, như trong Mục 2.5 và 2.8. Hatcher [@hatcher2002, Section 1.3] chứng minh phép phân loại các phép phủ được dùng ở Mục 2.6.
