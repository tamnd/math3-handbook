---
title: "Không gian mêtric, đa tạp và phức CW"
source: content/G27-dimension-and-continua/02-paracompact-spaces/07-pcpt-cw.md
source_hash: "0e8c0406"
translator: agent
reviewed_by: ""
---

Ba lớp không gian lớn là paracompact và Hausdorff. Với mỗi lớp, ta nêu kết quả chứng minh điều đó.

1. Không gian mêtric. Mỗi không gian khả mêtric là paracompact, theo định lý Stone (@thm:metz-stone). Mục 2.3 đã chỉ ra cách định lý Michael làm ngắn chứng minh đó.
2. Đa tạp. Một đa tạp tôpô theo nghĩa của G1 là Hausdorff và đếm được thứ hai (@def:ury-manifold). Nó là Lindelöf, vì một cơ sở đếm được cho các phủ con đếm được. Nó chính quy. Cho $x \in U$ với $U$ mở, và cho $(V, h)$ là một bản đồ tại $x$ (@def:ury-manifold). Chọn $r > 0$ sao cho quả cầu đóng $D = \overline{B}(h(x), r)$ nằm trong $h(U \cap V)$, và đặt $K = h^{-1}(D)$ và $W = h^{-1}(B(h(x), r))$. Khi đó $W$ mở trong $X$ và chứa $x$. Tập $K$ compact, nên nó đóng trong không gian Hausdorff $X$ (@thm:tcpt-compact-closed), và $\overline{W} \subseteq K \subseteq U$. Một không gian Hausdorff là $T_1$, nên $X$ chính quy theo @prop:sax-regular-nbhd. Theo Mục 2.3, một không gian Lindelöf chính quy là paracompact.
3. Phức CW. Mỗi phức CW (@def:cw-complex) là paracompact và Hausdorff [@hatcher2017, Proposition 1.20]. Hatcher dựng một phân hoạch đơn vị từng ô một, và chữ “paracompact” của ông bao gồm cả điều kiện Hausdorff.

Điều kiện đếm được thứ hai là quan trọng. Đường thẳng dài của G1 (@prop:metz-long-line) là Hausdorff, và mỗi điểm khác điểm đầu tiên $(0, 0)$ của nó có một lân cận đồng phôi với một khoảng mở. @prop:pcpt-omega-one chỉ ra rằng nó không paracompact, và @exr:pcpt-long-line chỉ ra nhiều hơn: không có ánh xạ liên tục đơn ánh nào từ nó vào một không gian mêtric.

Các không gian thần kinh của Mục 2.6 là paracompact. Không gian $|N(\mathcal{U})|_m$ là một không gian mêtric, nên ý 1 áp dụng được. Không gian $|N(\mathcal{U})|_w$ là một phức CW có các ô là các đơn hình mở, nên theo ý 3 nó paracompact và Hausdorff.

::: check chk:pcpt-cw
1. Vì sao một không gian thỏa tiên đề đếm được thứ hai là Lindelöf?
2. Tập mở $(0, 1)^2 \setminus \{ (\tfrac12, \tfrac12) \}$ của mặt phẳng có paracompact không?
:::
