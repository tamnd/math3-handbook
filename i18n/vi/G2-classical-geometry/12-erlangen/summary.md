---
title: Tóm tắt
source: content/G2-classical-geometry/12-erlangen/summary.md
source_hash: "7e8c3e6a"
translator: agent
reviewed_by: ""
---

- Một hình học Klein là một tập cùng với một nhóm bắc cầu, và các định lý của nó nói về các bất biến của nhóm (@def:erl-klein-geometry, @def:erl-invariant). Nhóm càng lớn thì càng ít bất biến.
- Các nhóm Euclid, đồng dạng, afin và xạ ảnh tạo thành một dãy, và một định lý của một nhóm lớn hơn đúng cho mỗi nhóm nhỏ hơn (@thm:erl-hierarchy). Một chứng minh của một tính chất bất biến có thể bắt đầu từ một hình của mỗi quỹ đạo (@prop:erl-transfer).
- Một không gian thuần nhất là tập các lớp kề của một nhóm con ổn định (@thm:erl-homogeneous). Ba mặt phẳng metric là $\mathrm{E}(2) / \mathrm{O}(2)$, $\mathrm{O}(3) / \mathrm{O}(2)$ và $\mathrm{O}^+(2,1) / \mathrm{O}(2)$ (@ex:erl-three-quotients), và trong mỗi mặt phẳng, khoảng cách là một bất biến đầy đủ của các cặp điểm (@prop:erl-invariants-pairs).
- Trong mô hình Klein, mặt phẳng hyperbolic là phần trong của một cônic, các chuyển động của nó là các ánh xạ xạ ảnh giữ cônic, và $d_K = \tfrac12 |\log (A, B; P, Q)|$ (@thm:erl-klein-distance, @thm:erl-klein-isometric). Một cônic không có điểm thực cho khoảng cách eliptic (@prop:erl-elliptic-cayley-klein), và khoảng cách Euclid là một giới hạn (@prop:erl-euclidean-limit).
- Phép phản xạ $r_v(x) = x - 2 B(x, v) / B(v, v) \, v$ của một dạng đưa $x$ tới $y$ khi $v = x - y$ (@def:erl-form-reflection, @lem:erl-reflection-moves-vector). Một chứng minh duy nhất viết mỗi phép đẳng cự của $S^2$, $\mathrm{E}^2$ và $\mathbf{H}^2$ thành nhiều nhất ba phép phản xạ (@thm:erl-three-reflections).
- Mỗi phần tử của $\mathrm{O}(B)$, với một dạng không suy biến trên $\mathbb{R}^n$, là tích của nhiều nhất $n$ phép phản xạ, và $-I$ cần đúng $n$ (@thm:erl-cartan-dieudonne). @alg:erl-three-reflections phân tích một phép đẳng cự của mỗi mặt phẳng trong ba mặt phẳng bằng một công thức.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(X, G)$ | một hình học Klein | @sec:erl-program |
| $G / H$ | tập các lớp kề trái của $H$ trong $G$ | @sec:erl-homogeneous |
| $\kappa$ | phép chiếu xuyên tâm từ $\mathbf{H}^2$ tới mô hình Klein | @sec:erl-cayley-klein |
| $d_K$ | khoảng cách Cayley-Klein | @sec:erl-cayley-klein |
| $\mathrm{O}(B)$ | nhóm các ánh xạ tuyến tính giữ một dạng song tuyến tính đối xứng không suy biến $B$ | @sec:erl-three-reflections |
| $r_v$ | phép phản xạ của một dạng song tuyến tính đối xứng $B$ qua một vectơ không đẳng hướng $v$ | @sec:erl-three-reflections |
