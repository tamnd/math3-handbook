---
title: "Ghi chú"
source: content/S16-euclidean-geometry/08-circle-theorems/notes.md
source_hash: "63c58568"
translator: agent
reviewed_by: ""
---

## Lịch sử

Quyển III của bộ *Cơ sở* của Euclid là quyển về đường tròn, và phần lớn chương này có trong đó [@heath1908, Volume 2]. Mệnh đề 1 tìm tâm của một đường tròn cho trước bằng đường trung trực của một dây cung. Mệnh đề 3 nói rằng một đường thẳng đi qua tâm chia đôi một dây cung không phải là đường kính khi và chỉ khi nó vuông góc với dây cung đó, chính là @thm:cir-chord-perp. Các Mệnh đề 16 đến 19 nói về tiếp tuyến. Đường thẳng vuông góc với một đường kính tại đầu mút của nó nằm bên ngoài đường tròn, và tiếp tuyến vuông góc với bán kính tại tiếp điểm. Euclid không có một từ chung để chỉ một đường thẳng gặp một đường cong tại một điểm. Định nghĩa của ông về một đường thẳng “tiếp xúc” với đường tròn là định nghĩa ta dùng, và nó chỉ đúng với đường tròn, như @pit:cir-touch-cross cho thấy.

Mệnh đề 20 là định lý góc nội tiếp: góc ở tâm gấp đôi góc nội tiếp khi cả hai cùng chắn một cung. Euclid vẽ đường kính đi qua đỉnh góc, như chứng minh của ta, và các hình vẽ của ông cho thấy tâm nằm trong góc và nằm ngoài góc. Phần bình luận của Heath bàn về các trường hợp mà Euclid bỏ qua. Mệnh đề 21 cho @cor:cir-same-arc, Mệnh đề 22 cho @thm:cir-cyclic, Mệnh đề 31 cho góc nội tiếp chắn nửa đường tròn, và Mệnh đề 32 cho @thm:cir-tangent-chord. Các Mệnh đề 35 và 36 là hai dây cung cắt nhau và tiếp tuyến với cát tuyến. Euclid phát biểu chúng bằng hình chữ nhật: hình chữ nhật có các cạnh $PA$ và $PB$ có cùng diện tích với hình chữ nhật có các cạnh $PC$ và $PD$. Ông chứng minh chúng bằng định lý Pythagore và diện tích, không dùng tam giác đồng dạng, vì lý thuyết tỉ lệ của ông đến sau, ở Quyển V.

Góc nội tiếp chắn nửa đường tròn có câu chuyện lâu đời nhất. Nhà văn Diogenes Laertius, vào thế kỷ thứ ba sau Công nguyên, dẫn lời một tác giả trước đó là Pamphile. Theo Pamphile, Thales xứ Miletus là người đầu tiên vẽ một tam giác vuông nội tiếp trong một đường tròn, và ông đã dâng một con bò lên các vị thần vì điều đó [@heath1908; @oconnor1999ts]. Câu chuyện được kể khoảng tám trăm năm sau thời Thales, nên nó không phải là bằng chứng tốt. Ở nhiều nước, kết quả này vẫn được gọi là định lý Thales.

Tên gọi phương tích của một điểm mới hơn nhiều. Jakob Steiner dùng từ *Potenz* cho tích $PA \cdot PB$ trong một bài báo năm 1826, và ông dùng nó để nghiên cứu các họ đường tròn [@steiner1826b]. Sách tiếng Pháp vẫn gọi nó là *puissance* của điểm. Coxeter và Greitzer trình bày theo cách hiện đại [@coxeter1967].

## Đi tiếp đến đâu

Chương 9 dùng @prop:cir-three-points để cho mỗi tam giác một đường tròn đi qua ba đỉnh, và tìm một đường tròn tiếp xúc với ba cạnh, chính là đường tròn của @ex:cir-tangent-lengths. Nhiều chứng minh trong chương đó dùng @thm:cir-cyclic-converse để chỉ ra bốn điểm cùng nằm trên một đường tròn, theo cách của @exr:cir-altitudes. Chương 11 phát biểu tiên đề về hai đường tròn cắt nhau, và dùng nó để dựng hai tiếp tuyến kẻ từ một điểm bên ngoài: theo @cor:cir-semicircle, các tiếp điểm nằm trên đường tròn đường kính $OP$.

Trong Chương 12, đường tròn tâm $(a, b)$ bán kính $r$ có phương trình $(x - a)^2 + (y - b)^2 = r^2$. Vế trái trừ đi $r^2$, tại một điểm $P$, là phương tích của $P$, nên @prop:cir-power trở thành một sự kiện về một phương trình bậc hai và hai nghiệm của nó. Trong lượng giác, định lý góc nội tiếp cho định lý sin: trong một tam giác có các cạnh $a$, $b$, $c$ nội tiếp đường tròn bán kính $R$, $a = 2R \sin A$.

## Các sách khác

Kiselev [@kiselev2006] trình bày dây cung, tiếp tuyến và góc nội tiếp trong một chương ngắn và cẩn thận, với nhiều bài toán dựng hình. Hadamard [@hadamard2008] chứng minh các định lý tương tự và thêm một loạt dài bài tập khó về đường tròn, với phương tích của một điểm và trục đẳng phương. Jacobs [@jacobs2003] dành hai chương cho đường tròn và đưa ra nhiều bài toán tính toán. Coxeter và Greitzer [@coxeter1967] bắt đầu từ phương tích của một điểm và đi tiếp đến trục đẳng phương và phép nghịch đảo. Rusczyk [@rusczyk2006] có một chương dài về đường tròn với các bài toán thi, và mục về phương tích của một điểm trong đó là một bước tiếp theo tốt sau @exr:cir-power-line.
