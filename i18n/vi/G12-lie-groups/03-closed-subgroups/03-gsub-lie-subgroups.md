---
title: "Các nhóm con Lie"
source: content/G12-lie-groups/03-closed-subgroups/03-gsub-lie-subgroups.md
source_hash: "1a7feb14"
translator: agent
reviewed_by: ""
---

Đường thẳng trù mật $L_{\sqrt 2}$ không đóng, nhưng nó không hề là một tập con hỗn độn. Nó là ảnh của nhóm Lie $\mathbb{R}$ qua một đồng cấu đơn ánh. Các nhóm con như vậy xuất hiện thường xuyên, vì mỗi đại số con ứng với một nhóm con như vậy (Chương 4). Chúng cần một tên riêng.

::: definition def:gsub-lie-subgroup (Nhóm con Lie) {lean="none: định nghĩa dùng đa tạp con dìm, mà Mathlib không có"}
Một **nhóm con Lie** của một nhóm Lie $G$ là một nhóm con $H$ cùng một tôpô và một cấu trúc trơn làm cho $H$ thành một nhóm Lie và làm cho phép bao hàm $H \to G$ thành một [[immersion|phép dìm]].
:::

Tôpô của $H$ không nhất thiết là tôpô không gian con. Nó có thể có nhiều tập mở hơn. Trên $L_{\sqrt 2}$ ta lấy tôpô của $\mathbb{R}$. Khi đó các lần trở lại của đường thẳng, vốn hội tụ đến $(0, 0)$ trong $T^2$, không hội tụ trong $L_{\sqrt 2}$. Theo cách nói của G4, $H$ là một [[immersed-submanifold|đa tạp con dìm]]. Một nhóm con đóng là một nhóm con Lie theo @thm:gsub-closed-subgroup.

Nếu $F \colon K \to G$ là một đồng cấu đơn ánh bất kỳ giữa các nhóm Lie thì $F$ là một phép dìm (@prop:gliea-constant-rank). Vậy $F(K)$ là một nhóm con Lie, với cấu trúc trơn của $K$.

::: proposition prop:gsub-embedded-closed (Nhúng nghĩa là đóng) {lean="none: phát biểu dùng nhóm con Lie, mà thư viện này chưa định nghĩa"}
Cho $H$ là một nhóm con Lie của $G$, với tôpô của $H$ có một cơ sở đếm được. Khi đó $H$ là một đa tạp con nhúng của $G$ khi và chỉ khi $H$ là một tập con đóng của $G$.
:::

::: proof
Cho $H$ đóng. Theo @thm:gsub-closed-subgroup, có một nhóm Lie $H'$ với cùng các phần tử và là một đa tạp con nhúng. Phép bao hàm $H \to G$ trơn và có giá trị trong $H'$, nên ánh xạ đồng nhất $H \to H'$ trơn (@thm:sie-immersed-smooth). Nó là một đồng cấu song ánh giữa các nhóm Lie, và $H$ có một cơ sở đếm được. Vậy nó là một vi phôi theo @cor:gliea-bijective.

Cho $H$ nhúng. Trong một bản đồ lát cắt tại $e$, ta thấy một tập mở $U \ni e$ của $G$ sao cho $H \cap U$ đóng trong $U$. Cho $x$ nằm trong bao đóng $\bar H$. Tập $xU^{-1}$ là một lân cận của $x$, nên nó chứa một $h \in H$ nào đó. Viết $h = xu^{-1}$ với $u \in U$. Khi đó $u = h^{-1}x$ nằm trong $\bar H$, vì $\bar H$ là một nhóm con. Vậy $u$ là một điểm của $U$ và là giới hạn của một dãy của $H$. Từ một chỉ số nào đó trở đi, dãy nằm trong $U$, vì $U$ mở. Do $H \cap U$ đóng trong $U$, ta được $u \in H$, và $x = hu \in H$.
:::

Chứng minh cho nhiều hơn thế. Một nhóm con đóng ở gần một điểm của nó thì đóng ở mọi nơi, vì các phép tịnh tiến đưa hình ảnh tại $e$ đến mỗi điểm.

::: pitfall pit:gsub-countable
Nếu không có cơ sở đếm được, điều này sai. Nhóm $\mathbb{R}$ với tôpô rời rạc là một đa tạp có số chiều $0$ nếu ta không đòi hỏi một cơ sở đếm được. Phép bao hàm của nó vào $\mathbb{R}$ thông thường là một phép dìm đơn ánh với ảnh đóng. Nhưng nó không phải là một phép nhúng. Trong cuốn sách này, mỗi đa tạp có một cơ sở đếm được. Ta nêu giả thiết đó ở nơi một chứng minh dùng nó.
:::

::: check chk:gsub-lie-subgroups
1. Những tập mở nào của nhóm Lie $L_{\sqrt 2}$ không có dạng $L_{\sqrt 2} \cap U$ với $U$ mở trong $T^2$? Hãy cho một tập.
2. $\mathbb{Q}$, với tôpô rời rạc, có phải là một nhóm con Lie của $\mathbb{R}$ không? Đại số Lie của nó là gì?
3. Cho $F \colon K \to G$ là một đồng cấu đơn ánh giữa các nhóm Lie với $K$ compact. Chứng minh rằng $F(K)$ là một đa tạp con nhúng.
:::
