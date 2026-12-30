---
title: "Phần dư của beta N và lý thuyết tập hợp"
source: content/G27-dimension-and-continua/03-stone-cech-compactification/08-stch-set-theory.md
source_hash: "919b90a4"
translator: agent
reviewed_by: ""
---

Một số câu hỏi về $\mathbb{N}^*$ không có câu trả lời từ hệ tiên đề thông thường ZFC của lý thuyết tập hợp. Mục này phát biểu các kết quả đã biết, không kèm chứng minh.

## Những gì ZFC chứng minh được

Trọng lượng của một không gian là lực lượng nhỏ nhất của một cơ sở các tập mở của nó. Trong ZFC, không gian $\mathbb{N}^*$ có các tính chất sau.

1. Nó là một không gian Hausdorff compact có một cơ sở gồm các tập vừa mở vừa đóng, là các tập $\hat{A} \cap \mathbb{N}^*$, và trọng lượng của nó là $\mathfrak{c}$. Trọng lượng ít nhất là $\mathfrak{c}$, vì một họ hầu rời nhau gồm $\mathfrak{c}$ tập con vô hạn của $\mathbb{N}$ cho $\mathfrak{c}$ tập mở khác rỗng đôi một rời nhau.
2. Nó không có điểm cô lập (@thm:stch-beta-n-size).
3. Mỗi tập con $G_\delta$ khác rỗng có phần trong khác rỗng (@exr:stch-no-g-delta).
4. Nó là một F-không gian: hai tập mở rời nhau mà mỗi tập là một hợp đếm được của các tập đóng thì có các bao đóng rời nhau.

Một không gian Hausdorff compact có trọng lượng $\mathfrak{c}$, có một cơ sở gồm các tập vừa mở vừa đóng và có các tính chất 2, 3 và 4 được gọi là một không gian Parovičenko [@hartvanmill2025, Question 39].

## Những gì phụ thuộc vào giả thuyết continuum

Năm 1963, Parovičenko đã chứng minh rằng mỗi không gian Hausdorff compact khác rỗng có trọng lượng nhiều nhất là $\aleph_1$ là một ảnh liên tục của $\mathbb{N}^*$ [@parovicenko1963; see @dowhart2001, Introduction]. Ông cũng chứng minh rằng khi có giả thuyết continuum $\mathfrak{c} = \aleph_1$ (@def:cof-ch), mỗi không gian Parovičenko đồng phôi với $\mathbb{N}^*$ [@hartvanmill2025, Question 39]. Năm 1978, van Douwen và van Mill đã chứng minh điều ngược lại: nếu mỗi không gian Parovičenko đồng phôi với $\mathbb{N}^*$ thì giả thuyết continuum đúng [@vandouwenvanmill1978].

Một không gian là thuần nhất tôpô khi với mỗi hai điểm của nó, có một phép đồng phôi của không gian đó ánh xạ điểm thứ nhất thành điểm thứ hai. Năm 1956, Rudin đã chứng minh rằng khi có giả thuyết continuum, $\mathbb{N}^*$ không thuần nhất tôpô [@rudin1956].

Một song ánh $\sigma$ giữa hai tập con đối hữu hạn của $\mathbb{N}$, với miền xác định $D$, ánh xạ một siêu lọc tự do $p$ thành siêu lọc sinh bởi các tập $\sigma(A \cap D)$, $A \in p$. Đây là một phép đồng phôi của $\mathbb{N}^*$. Các phép đồng phôi như vậy được gọi là tầm thường, và chỉ có $\mathfrak{c}$ phép như vậy. Trong cùng bài báo đó, Rudin đã chứng minh rằng khi có giả thuyết continuum, $\mathbb{N}^*$ có $2^{\mathfrak{c}}$ phép đồng phôi lên chính nó. Shelah đã chứng minh rằng điều sau phi mâu thuẫn với ZFC: mỗi phép đồng phôi của $\mathbb{N}^*$ lên chính nó là tầm thường [@shelah1982]. Vậy ZFC không quyết định được có tồn tại hay không một phép đồng phôi không tầm thường.

Cuốn sách G43 Tôpô lý thuyết tập hợp, đang trong kế hoạch, sẽ nghiên cứu những câu hỏi này, cùng với phương pháp cưỡng bức mà kết quả của Shelah cần đến.

::: check chk:stch-set-theory
1. Vì sao $\mathbb{N}^*$ có trọng lượng nhiều nhất là $\mathfrak{c}$?
2. Ánh xạ $n \mapsto n + 1$ là một song ánh từ $\mathbb{N}$ lên một tập đối hữu hạn. Cho $E$ và $O$ là tập các số chẵn và tập các số lẻ. Chỉ ra rằng phép đồng phôi mà song ánh này cảm sinh ánh xạ $\hat{E} \cap \mathbb{N}^*$ lên $\hat{O} \cap \mathbb{N}^*$ và ngược lại, nên nó không có điểm bất động.
:::
