---
title: "Hàm sinh và giả thuyết Arnold cho xuyến"
source: content/G16-symplectic-geometry/12-generating-functions-arnold/index.md
source_hash: "e46e059a"
translator: agent
reviewed_by: ""
---

Một dòng Hamilton có thể trộn một xuyến mạnh đến mức dường như không điểm nào còn ở chỗ cũ. Chương này chứng minh rằng luôn có một số điểm trở về chỗ của mình tại thời điểm $1$. Trên $T^{2n}$ có ít nhất $2n + 1$ điểm như vậy, dù chuyển động dài đến đâu. Đây là định lý của Conley và Zehnder, trường hợp đầu tiên, trong mọi số chiều chẵn, của một giả thuyết của Arnold.

@fig:genf-mixing cho thấy một chuyển động như vậy của $T^2$. Nó là tích của bốn phép trượt, và mỗi phép trượt là một dòng Hamilton. Một lưới trở thành một hình gồm các nếp gấp dài.

::: figure fig:genf-mixing {fig=g16-genf-mixing width=0.95}
Một chuyển động của $T^2$ bằng bốn phép trượt với biên độ $.4$. (a) Một lưới trên hình vuông $[0, 1]^2$ có các cạnh đối diện được dán lại. (b) Ảnh của lưới sau bốn phép trượt, vẽ trên mặt xuyến. Các chấm là $14$ điểm bất động mà chương trình tìm được.
:::

Ba câu hỏi dẫn dắt ta. Vì sao một chuyển động lớn phải có các điểm bất động, khi không còn ước lượng nào về độ lớn của nó? Bao nhiêu điểm phải trở về, và số đó có phải là số tốt nhất có thể không? Và phần nào của chứng minh là riêng cho xuyến?

Ta cắt chuyển động thành các bước nhỏ. Mỗi bước nhỏ đến từ một hàm của $2n$ biến, hàm sinh của nó. Ta cộng các hàm này dọc theo một đường gãy. Các điểm tới hạn của tổng là các điểm bất động mà ta tìm, và tôpô chặn dưới số các điểm đó.

## Đường đi qua chương

@sec:genf-opening giải thích vì sao các định lý thường gặp về điểm bất động không nói gì về những chuyển động như vậy, và @sec:genf-arnold phát biểu giả thuyết của Arnold. @sec:genf-generating chuyển một dòng Hamilton trên $T^{2n}$ thành một hàm duy nhất, tác dụng rời rạc. Hàm này là một dạng toàn phương cộng với một hàm bị chặn.

@sec:genf-conley-zehnder chứng minh cận $2n + 1$ bằng các tích của các lớp đối đồng điều. @sec:genf-morse xét trường hợp mọi điểm bất động đều không suy biến. @sec:genf-examples chỉ ra rằng cả hai cận đều là tốt nhất trên $T^2$. @sec:genf-zero-section áp dụng phương pháp này cho lát cắt không của $T^*T^n$. Hai mục cuối phát biểu các kết quả mà không chứng minh, về đồng điều Floer (@sec:genf-next) và về các ánh xạ của một hình vành khăn (@sec:genf-link-dynamics).

Nếu bạn chỉ cần định lý chính, hãy đọc @sec:genf-generating và @sec:genf-conley-zehnder.

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu các dạng của giả thuyết của Arnold, và nói những gì đã biết;
- tính hàm sinh của một ánh xạ symplectic nhỏ;
- viết các điểm bất động của một ánh xạ Hamilton của $T^{2n}$ thành các điểm tới hạn của một tác dụng rời rạc;
- chứng minh rằng một hàm sinh toàn phương ở vô cực trên $T^m \times \mathbb{R}^k$ có ít nhất $m + 1$ điểm tới hạn, và ít nhất $2^m$ nếu mọi điểm tới hạn đều không suy biến;
- nêu các ánh xạ của $T^2$ có đúng ba điểm bất động và các ánh xạ có đúng bốn điểm bất động;
- chứng minh rằng lát cắt không của $T^*T^n$ gặp mỗi ảnh Hamilton của nó.

## Kiến thức cần có

Từ Chương 3 ta dùng nhóm các ánh xạ Hamilton (@thm:hflw-ham-group), thông lượng (@def:hflw-flux) và cận cho các chu kỳ ngắn (@exr:hflw-small-period). Từ Chương 4 ta dùng các ánh xạ ở gần ánh xạ đồng nhất (@thm:lagr-small-fixed-points) và số tự giao (@thm:lagr-self-intersection).

Từ các cuốn khác ta dùng định lý ánh xạ co (@thm:cmap-banach), các định lý hàm ngược và hàm ẩn (@thm:inverse-function, @thm:implicit-function), bổ đề Poincaré (@thm:drc-poincare-lemma) và sự tồn tại của dòng khi trường tăng không quá tuyến tính (@prop:exu-linear-growth). Phần tôpô là đối đồng điều kỳ dị với các dãy khớp và phép cắt bỏ của nó (@thm:coh-cohomology-axioms, @thm:exc-long-exact), bổ đề năm (@prop:exc-five-lemma), tích cup tương đối (@eq:cup-relative), định lý Künneth (@thm:cup-kunneth) và vành của xuyến (@prop:cup-tn).

Các dấu là các dấu của cả cuốn sách. Trên $T^{2n} = \mathbb{R}^{2n}/\mathbb{Z}^{2n}$ ta viết $z = (x, y)$, trong đó $x$ giữ vai trò của $q$ và $y$ giữ vai trò của $p$. Vậy $\omega_0 = \sum_j dx_j \wedge dy_j$, và các phương trình Hamilton là $x' = \partial H/\partial y$ và $y' = -\partial H/\partial x$. Một dấu phẩy trên một điểm, như trong $(x', y')$, chỉ ảnh của điểm $(x, y)$. Tác dụng của một đường là tích phân của $\langle y, dx \rangle - H\,dt$. Chuẩn của một ma trận là chuẩn toán tử của nó.
