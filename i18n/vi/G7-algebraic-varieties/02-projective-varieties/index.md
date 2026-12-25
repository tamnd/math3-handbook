---
title: "Đa tạp xạ ảnh"
source: content/G7-algebraic-varieties/02-projective-varieties/index.md
source_hash: "ecd57629"
translator: agent
reviewed_by: ""
---

Hãy chiếu một chiếc đèn pin vào tường. Rìa của vùng sáng là một elip, và khi bạn quay đèn dọc theo tường, nó mở ra thành một parabol rồi thành một nhánh của một hypebol. Ánh sáng lúc nào cũng là một hình nón, và bức tường là một mặt phẳng cắt nó (@fig:pvar-opening). Ở trường học ba đường cong có ba tên gọi và ba phương trình. Chúng là ba đường cong, hay là ba góc nhìn của một đường cong?

::: figure fig:pvar-opening {fig=g7-pvar-opening width=0.95}
Mặt nón $x^2 + y^2 = z^2$ và ba mặt phẳng. Mặt phẳng ở (a) cắt nó theo một elip, mặt phẳng ở (b) theo một parabol, và mặt phẳng ở (c) theo một hypebol. Mỗi đường thẳng của mặt nón gặp mỗi mặt phẳng tại nhiều nhất một điểm.
:::

Một điểm của bức tường là một đường thẳng đi qua bóng đèn. Vậy ta hãy quên bức tường và giữ lại các đường thẳng. Tập mọi đường thẳng đi qua $0$ trong $k^{n+1}$ là không gian xạ ảnh $n$ chiều. Nó chứa không gian afin $\mathbb{A}^n$ của @def:avar-affine-space, và nó có thêm các điểm, là các điểm ở vô cực, nơi các đường thẳng song song gặp nhau. Trong không gian này elip, parabol và hypebol là một đường cong. Chúng chỉ khác nhau ở những điểm mà mặt phẳng của hình vẽ không cho thấy.

Chương này xây dựng không gian xạ ảnh và các tập không điểm trong đó. Hai định lý chuyển cuốn từ điển của @thm:avar-dictionary sang: Nullstellensatz cho các iđêan thuần nhất, và mô tả những gì một đa tạp afin có thêm ở vô cực. Cái được là một loạt mệnh đề không có ngoại lệ. Hai đường thẳng trong một mặt phẳng luôn gặp nhau, một đường thẳng gặp một đường conic tại hai điểm khi ta đếm đúng cách, và chỉ có một đường conic hạng $3$ nếu không phân biệt các phép đổi tọa độ, khi $\operatorname{char} k \ne 2$.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán với các tọa độ thuần nhất, và chuyển qua lại giữa không gian xạ ảnh và các mảnh afin chuẩn của nó;
- dùng Nullstellensatz xạ ảnh để quyết định các dạng có không điểm chung hay không, và để tìm iđêan của một đa tạp xạ ảnh;
- tìm bao đóng xạ ảnh của một đa tạp afin và các điểm ở vô cực của nó, và nói vì sao các phương trình của các phần tử sinh có thể không đủ;
- phân loại các mặt bậc hai theo hạng, trong mọi đặc số trừ $2$;
- chứng tỏ rằng ba mặt bậc hai cắt ra đường bậc ba xoắn, còn hai trong số chúng thì không;
- di chuyển các điểm ở vị trí tổng quát tuyến tính bằng một ánh xạ xạ ảnh, và tìm đường conic đi qua năm điểm;
- đếm các điểm của một đa tạp xạ ảnh trên một trường hữu hạn.

## Kiến thức cần có

Từ Chương 1 bạn cần không gian afin với tôpô Zariski của nó (@def:avar-affine-space, @def:avar-topology), iđêan $I(X)$ của một đa tạp, và các đa tạp bất khả quy (@def:avar-irreducible). Từ A4 bạn cần [[affine-variety|đa tạp afin]], tức là các tập không điểm của Chương 11, và tính phân tích duy nhất trong một [[multivariate-polynomial-ring|vành đa thức nhiều biến]] (Chương 5). Từ A7 bạn cần [[radical-of-ideal|căn của iđêan]], [[noetherian-space|không gian Noether]] và [[irreducible-component|các thành phần bất khả quy]] (Chương 1), và [[hilbert-nullstellensatz|định lý không điểm Hilbert]] (Chương 6). Từ A1 bạn cần số chiều của một tổng các [[subspace|không gian con]] (Chương 5), và từ A2 dạng chéo của một ma trận đối xứng, trong đó ta thay nó bằng một [[congruent-matrices|ma trận tương đẳng]] (Chương 10). Các phép đếm ở cuối chương dùng các [[finite-field|trường hữu hạn]] của A5 (Chương 5).
