---
title: "Ghi chú"
source: content/F13-proof-theory/06-indp-unprovable/notes.md
source_hash: "8e9e1013"
translator: agent
reviewed_by: ""
---

## Lịch sử

R. L. Goodstein công bố định lý của mình năm 1944 [@goodstein1944]. Bài báo nảy sinh từ việc nghiên cứu chứng minh của Gentzen về tính phi mâu thuẫn của $\mathsf{PA}$, và M. Rathjen đã kể lại câu chuyện của bài báo từ các bức thư do J. von Plato tìm thấy [@rathjen2015]. Goodstein gửi bài cho A. Church năm 1942, với nhan đề “A note on Gentzen's theorem”. Người phản biện là P. Bernays. Bản đầu tiên khẳng định rằng một mệnh đề nào đó về các dãy số thứ tự giảm không có chứng minh trong lý thuyết số. Bernays chỉ ra rằng mệnh đề này nói về *mọi* dãy giảm, và do đó thậm chí không viết được trong ngôn ngữ của lý thuyết số. Goodstein bỏ khẳng định ấy đi và đổi nhan đề. Các dãy của ông tổng quát hơn các dãy của ta: các cơ số được phép tăng theo cách tùy ý, như trong @exr:indp-other-bases.

Vậy trong một thời gian dài, chưa có ví dụ nào về một mệnh đề không chứng minh được đến từ toán học thông thường. Các câu của Gödel nói về các chứng minh. J. Paris và L. Harrington đưa ra ví dụ đầu tiên năm 1977, với nguyên lý ngày nay mang tên hai ông [@paris1977]. Chứng minh của họ đi qua tính phi mâu thuẫn: trong $\mathsf{PA}$, nguyên lý kéo theo câu $\mathrm{Con}_{\mathsf{PA}}$, mà $\mathsf{PA}$ không chứng minh câu này. Năm 1981, J. Ketonen và R. Solovay so sánh các số $N$ của nguyên lý với các hàm $F_\alpha$ và tìm ra chúng tăng nhanh đến mức nào [@ketonen1981]. Ý tưởng tô màu bằng các chỗ khác nhau đầu tiên của các số thứ tự thuộc về công trình này. M. Loebl và J. Nešetřil đưa ra một chứng minh ngắn năm 1992 [@loebl1992]. Bản trình bày trong @sec:indp-paris-harrington lấy dãy giảm từ Goodstein và đo dãy ấy bằng các hệ số. Nhờ đó phép đếm cuối cùng ngắn, và ta không khẳng định rằng các cận của nó là tốt nhất.

L. Kirby và J. Paris trở lại với Goodstein năm 1982 [@kirby1982]. Họ dùng các mô hình của số học để chỉ ra rằng $\mathsf{PA}$ không chứng minh định lý của ông, ngay cả với các cơ số $2, 3, 4, \dots$, và họ nghĩ ra con hydra. Một năm sau, E. A. Cichon tìm ra con đường trực tiếp qua hệ thống phân cấp Hardy [@cichon1983], và @thm:indp-cichon là nhận xét của ông. Rathjen cho thấy chính Goodstein năm 1944 đã ở gần đến mức nào: với các công cụ của thời ấy, ta có thể làm chậm một dãy giảm cho đến khi nó là một dãy Goodstein [@rathjen2015].

H. Friedman tìm ra dạng hữu hạn của định lý Kruskal. S. Simpson viết ra các chứng minh năm 1985 [@simpson1985]. Ta chưa đọc bài báo ấy. Cận $k + i$ trong @thm:indp-friedman và lý thuyết $\mathsf{ATR}_0$ được lấy từ Định lý 2.6 trong một bài báo muộn hơn của G. Lee [@lee2014]. Bài này dùng cùng khái niệm phép nhúng và ghi nguồn của kết quả là Friedman và R. Smith. Từ năm 2003, A. Weiermann bắt đầu tìm các ranh giới chính xác, với các kết quả của R. Otter, J. Matoušek và M. Loebl về số lượng cây và về các phép nhúng cây [@weiermann2003].

## Các quy ước khác

Dãy Goodstein có khi bắt đầu với cơ số 2 và chỉ số 0, có khi với chỉ số 1, và một số cuốn sách đếm các bước chứ không đếm các cơ số. Vậy công thức của @thm:indp-cichon trông khác nhau từ cuốn sách này sang cuốn sách khác. Nếu dãy cơ bản của $\omega$ là $\omega[n] = n$ thì một bước từ $\omega^{\eta + 1}$ cho $b$ số hạng chứ không phải $b + 1$, và đối số của hàm Hardy phải được dời đi một đơn vị. Trong một số tài liệu, con hydra chỉ là một tập nút mà không có thứ tự của các con. Với các định lý của ta về mọi chiến lược, việc này không tạo ra khác biệt nào.

Dấu sao trong $[n, N] \to_* (m)^k_c$ là thông dụng trong các tài liệu. Không có dấu sao, mũi tên là định lý Ramsey hữu hạn.

Mathlib cũng có một con hydra. Tên `Relation.CutExpand` chỉ quan hệ trong đó một phần tử của một đa tập được thay bằng một số hữu hạn tùy ý các phần tử nhỏ hơn, và `WellFounded.cutExpand` nói rằng quan hệ này bị chặn dưới tốt nếu quan hệ giữa các phần tử bị chặn dưới tốt. Đây là @thm:onot-multiset của Chương 3. Định lý ấy bao gồm trực tiếp các hydra có chiều cao 2, và bao gồm các chiều cao lớn hơn khi ta lặp lại nó.

## Đi tiếp từ đây

Chương 8 chia $\mathsf{PA}$ thành các mức, và mỗi mức có phần riêng của mình trong hệ thống phân cấp tăng nhanh. Khi đó ta có thể đặt câu hỏi của chương này cho từng mức. Chương 10 có các lý thuyết nói về các tập hợp số, chẳng hạn $\mathsf{ATR}_0$. Ở đó, định lý Ramsey vô hạn viết được thành một câu. Mục 11.8 chứng minh định lý Kruskal và so sánh các phép nhúng cây với những số thứ tự lớn hơn $\varepsilon_0$. Các con số cho định lý Ramsey không có dấu sao thuộc về cuốn sách dự kiến D17, Lý thuyết Ramsey.

## Sách khác

Chương 4 trong cuốn sách của Schwichtenberg và Wainer [@schwichtenbergwainer2012] có các dãy Goodstein và nguyên lý Paris-Harrington, với dạng riêng của họ cho các hệ thống phân cấp. Cuốn sách của Graham, Rothschild và Spencer [@graham1990] là tài liệu chuẩn về định lý Ramsey và các cận của định lý này. Bài báo của Rathjen [@rathjen2015] ngắn và có thể đọc sau chương này.
