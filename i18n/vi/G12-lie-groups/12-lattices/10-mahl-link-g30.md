---
title: "Dàn trong các nhóm nửa đơn"
source: content/G12-lie-groups/12-lattices/10-mahl-link-g30.md
source_hash: "58b35597"
translator: agent
reviewed_by: ""
---

Mục này giới thiệu trước lý thuyết tổng quát về dàn, chủ đề của G30 Dàn và tính cứng. Các mục khác không dùng nó. Nó phát biểu ba định lý mà không chứng minh.

## Ba định lý về mọi dàn {#sec:mahl-link-g30-theorems}

Ta đã chứng minh rằng một số nhóm là dàn. Chiều ngược lại hỏi điều gì đúng với một dàn $\Gamma$ chưa biết trong một nhóm Lie nửa đơn $G$. Câu trả lời là $\Gamma$ biết nhiều về $G$, và $\Gamma$ thường đến từ số học.

**Tính trù mật.** Cho $G$ là một nhóm Lie nửa đơn liên thông không có nhân tử compact, cho $\Gamma$ là một dàn trong $G$, và cho $\rho$ là một biểu diễn của $G$ trên một không gian vectơ thực hữu hạn chiều. *Định lý trù mật* Borel nói rằng mọi ma trận $\rho(g)$ là một tổ hợp tuyến tính của các ma trận $\rho(\gamma)$ với $\gamma \in \Gamma$ [@borel1960]. Vậy một không gian con bất biến dưới $\Gamma$ thì bất biến dưới $G$. Với $SL(n, \mathbb{Z})$, ta có thể thấy điều này trong biểu diễn chuẩn: các ma trận $I$ và $I + E_{ij}$ với $i \ne j$, cùng với các tích của chúng, sinh ra không gian mọi ma trận.

**Tính cứng.** Trong $\mathbb{R}^n$, mọi thay đổi nhỏ của một cơ sở cho một dàn mới. Trong một nhóm nửa đơn, một thay đổi nhỏ của một dàn thường chỉ cho một dàn liên hợp. *Tính cứng địa phương* này là một định lý với các dàn đối compact bất khả quy, tức là các dàn không phải là tích của các dàn trong hai nhân tử, sai khác chỉ số hữu hạn. Ở đây $G$ liên thông và không có nhân tử compact, và về mặt địa phương nó không là nhóm $SL(2, \mathbb{R})$. Các sách [@raghunathan1972; @margulis1991] trình bày các định lý như vậy. Ngoại lệ là có thật: các hình dạng của các mặt hyperbolic có giống $2$ trở lên lập thành các họ với nhiều tham số, và mỗi mặt cho một dàn đối compact trong $PSL(2, \mathbb{R})$.

**Tính số học.** Các dàn $SL(n, \mathbb{Z})$ và $H_{\mathbb{Z}}$ của chương này là các điểm nguyên của các nhóm ma trận. Giả sử $G$ liên thông với tâm hữu hạn và không có nhân tử compact, và $\Gamma$ bất khả quy. Cũng giả sử $G$ chứa một nhóm con đóng đẳng cấu với $\mathbb{R}^2$ có các ma trận phụ hợp chéo hóa được trên $\mathbb{R}$ (*hạng thực* ít nhất là $2$). Một định lý của Margulis nói rằng khi đó $\Gamma$ là một nhóm *số học*. Điều này có nghĩa là, sai khác chỉ số hữu hạn và các nhân tử compact, $\Gamma$ là nhóm các điểm nguyên của một nhóm ma trận được định nghĩa bởi các đa thức có hệ số hữu tỉ [@margulis1991]. Nhóm $SL(n, \mathbb{R})$ có hạng thực $n - 1$, nên mọi dàn trong $SL(3, \mathbb{R})$ là số học. Trong $SL(2, \mathbb{R})$, điều này sai. Trong đó có không đếm được các dàn đối compact đôi một không liên hợp, nhưng chỉ có đếm được các dàn số học, sai khác liên hợp.
