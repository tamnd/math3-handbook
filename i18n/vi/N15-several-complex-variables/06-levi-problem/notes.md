---
title: "Ghi chú"
source: content/N15-several-complex-variables/06-levi-problem/notes.md
source_hash: "72474930"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phần ghi chú của Chương 4 kể câu chuyện về bài toán Levi từ năm 1910 đến năm 1954. Dưới đây là các phần khác của câu chuyện đó. Cuốn sách của Behnke và Thullen năm 1934 nêu ba vấn đề chính: bài toán Levi, hai bài toán Cousin, và phép xấp xỉ [@noguchi2018]. Bài toán Cousin thứ nhất đã được Cousin giải năm 1895 cho các tích của những miền phẳng [@cousin1895; @norguet1954]. Theo lời kể của Oka, trong một thời gian dài đó vẫn là trường hợp duy nhất, cho đến khi một công thức của Weil năm 1935 mở ra một con đường mới [@oka1953].

Oka giải các bài toán Cousin và bài toán xấp xỉ trên các miền chỉnh hình trong những bài báo từ năm 1936 đến năm 1939, và hai bài đầu tiên là [@oka1936; @oka1937]. Phương pháp của ông nhúng miền vào một đa đĩa có số chiều cao hơn [@noguchi2018]. Các lời giải của bài toán Levi trong mọi số chiều là của Oka, Bremermann và Norguet [@oka1953; @bremermann1954; @norguet1954]. Con đường trong chương này ra đời muộn hơn: đó là con đường của Hörmander, với các trọng thay cho các công thức tích phân [@hormander1965; @hormander1990].

## Đi tiếp từ đây

Chương 10 đưa cả hai bài toán Cousin về một ngôn ngữ chung: các hiệu $g_{ij}$ là đối chu trình, bài toán thứ nhất nói về $H^1(\Omega, \mathcal{O})$, và trở ngại trong bài toán thứ hai là một lớp trong $H^2(\Omega, \mathbb{Z})$. Ở đó, các đa tạp Stein thay chỗ cho các miền chỉnh hình. Trong Chương 11, hàm của @exr:lvpb-peak giúp ta tìm độ tăng của nhân Bergman ở biên. Chương 12 chứng minh lại @thm:lvpb-hyperplane, lần này có cận.

## Liên hệ: trọng trong lý thuyết về tính giải được

Trong N9, Mục 11.5 giải $P(\partial) E = \delta$ cho mỗi toán tử $P \ne 0$ có hệ số hằng. Chứng minh ở đó nhân với một thừa số $e^{\lambda \eta \cdot x}$, và phép nhân này đưa toán tử ra xa các không điểm của biểu trưng của nó. Ở đây, thừa số $e^{-\varphi}$ thay đổi toán tử liên hợp của $\bar\partial$, và dạng Levi của $\varphi$ cho cận dưới. Trong cả hai trường hợp, nghiệm phải trả giá bằng độ tăng: nghiệm có thể lớn ở nơi trọng cho phép. Trong @lem:lvpb-separate, cái giá này lại chính là điều có lợi, vì ta được chọn nơi đó.

## Sách khác

Hörmander [@hormander1990] chứng minh định lý trong các Mục 4.2 đến 4.4, và các bài toán Cousin cho đa tạp Stein có trong Chương V của cuốn sách đó. Range [@range1986, Chương VI] và Krantz [@krantz2001, Chương 5] trình bày những chứng minh khác. Cuốn sách mở của Demailly [@demailly2012] còn suy ra lời giải từ định lý về phép chia của Skoda.

## Lean

Mathlib có nguyên lý cực đại ở dạng mà @exr:lvpb-lean dùng, `Complex.norm_le_of_forall_mem_frontier_norm_le` [@mathlib2026]. Ở đó ta không tìm thấy tính lồi chỉnh hình, tính giả lồi, định lý xấp xỉ của Runge hay các bài toán Cousin.
