---
title: Ghi chú
source: content/N7-functional-analysis/06-lp-duals-reflexivity/notes.md
source_hash: "7294fc31"
translator: agent
reviewed_by: ""
---

## Lịch sử

Frigyes Riesz đưa ra các không gian $L^p[a, b]$ năm 1910, và ông tìm ra các đối ngẫu của chúng với $1 < p < \infty$ [@riesz1910]. Ông làm việc với tích phân Lebesgue trên $[a, b]$, trước khi có các độ đo trừu tượng và định lý Radon-Nikodym. Ông viết một phiếm hàm qua hàm $F(x) = \varphi(\mathbf{1}_{[a, x]})$ và chặn các hiệu của nó, như trong @exr:refl-riesz1910. Chứng minh của Mục 6.2 bằng định lý Radon-Nikodym ra đời muộn hơn. Với $1 < p < \infty$, nó dùng được cho mọi độ đo, $\sigma$-hữu hạn hay không.

Năm 1912, Eduard Helly giải một bài toán mômen trên $C[a, b]$: tìm một phiếm hàm có các giá trị cho trước tại các hàm cho trước và có chuẩn bị chặn bởi một cận cho trước [@helly1912]. Điều kiện của ông có dạng của điều kiện 2 trong @lem:refl-helly, với vai trò của không gian và đối ngẫu của nó được đổi chỗ cho nhau. Năm 1927, Hans Hahn xét cùng câu hỏi đó trong các không gian định chuẩn [@hahn1927]. Trong cùng bài báo, ông gọi một không gian là chính quy khi phép nhúng chính tắc là toàn ánh, và đó là không gian phản xạ ngày nay. Cuốn sách năm 1932 của Banach cho các đối ngẫu của các không gian cổ điển [@banach1932].

James A. Clarkson đưa ra các không gian lồi đều năm 1936, và ông chứng minh rằng $L^p$ lồi đều với $1 < p < \infty$ [@clarkson1936]. David Milman chứng minh năm 1938 rằng mỗi không gian Banach lồi đều là chính quy [@milman1938]. B. J. Pettis đưa ra một chứng minh khác năm 1939, một cách độc lập [@pettis1939]. Chứng minh trong Mục 6.5 so sánh một vectơ của song đối ngẫu với các vectơ của $X$ trên hữu hạn phiếm hàm, nhờ bổ đề Helly.

Robert C. James xây dựng không gian của ông năm 1951 [@james1951]. Nó trả lời câu hỏi liệu một không gian đẳng cự với song đối ngẫu của nó có phản xạ hay không. Năm 1964, James chứng minh rằng một không gian Banach là phản xạ khi mỗi phiếm hàm bị chặn đạt chuẩn của nó [@james1964]. Năm 1934, Theophil H. Hildebrandt [@hildebrandt1934] cùng Grigorii Fichtenholz và Leonid Kantorovich [@fichtenholzkantorovich1934] mô tả đối ngẫu của một không gian các hàm bị chặn bằng các hàm tập cộng tính hữu hạn. Kôsaku Yosida và Edwin Hewitt nghiên cứu các hàm tập này cho một độ đo tổng quát năm 1952 [@yosidahewitt1952]. Công thức của môđun lồi bằng các vectơ đơn vị có trong [@goebelkirk1990].

## Đi tiếp từ đây

Chương 7 nghiên cứu các tôpô yếu. @eq:refl-helly-bidual nói rằng hình cầu đơn vị của $X$ trù mật trong hình cầu đơn vị của $X^{**}$ đối với một tôpô yếu hơn, và đó là định lý Goldstine. Một không gian Banach là phản xạ khi và chỉ khi hình cầu đơn vị đóng của nó compact trong tôpô yếu. Vậy trong một không gian phản xạ, mỗi dãy bị chặn có một dãy con hội tụ yếu. Điều này cho các điểm cực tiểu của các phiếm hàm lồi, và cho một chứng minh thứ hai của @prop:refl-attain. Chẳng hạn, một tích phân như $\int_0^1 \big( |f'|^p + |f|^p \big)$ với một điều kiện biên có một điểm cực tiểu trong không gian $W^{1,p}$ của @ex:refl-sobolev khi $1 < p < \infty$. Với $p = 1$, cùng bài toán đó có thể không có nghiệm trong các hàm liên tục tuyệt đối.

## Sách khác

[@folland1999, Section 6.2] tìm các đối ngẫu của $L^p$ bằng định lý Radon-Nikodym, như trong Mục 6.2. [@brezis2011, Chapter 3] nghiên cứu các không gian phản xạ và chứng minh định lý Milman-Pettis bằng các tôpô yếu. [@brezis2011, Chapter 4] chứng minh rằng $L^p$ phản xạ bằng tính lồi đều rồi mới tìm đối ngẫu của nó, theo thứ tự ngược với chương này. [@albiackalton2016] trình bày chi tiết không gian James và song đối ngẫu của nó.

Trong Mathlib [@mathlib2026], phép nhúng chính tắc là `NormedSpace.inclusionInDoubleDual`, và `NormedSpace.inclusionInDoubleDualLi` là cùng ánh xạ đó, xem như một phép đẳng cự tuyến tính, như trong @exr:refl-lean. Phép ghép cặp song tuyến tính bị chặn của $L^p$ và $L^q$ là `ContinuousLinearMap.lpPairing`, và nó cho cận $\lVert \varphi_g \rVert \le \lVert g \rVert_q$. Các không gian lồi đều là lớp `UniformConvexSpace`, và mỗi không gian tích trong là một không gian như vậy. Mathlib chưa có phát biểu rằng phép ghép cặp này là toàn ánh lên đối ngẫu, chưa có các không gian định chuẩn phản xạ và chưa có định lý Milman-Pettis.
