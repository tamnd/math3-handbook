---
title: "Liên kết: hầu mọi liên phân số"
source: content/T8-diophantine-approximation/02-continued-fractions-revisited/09-dcfr-link-gauss.md
source_hash: "4ff35882"
translator: agent
reviewed_by: ""
---

## Các thương riêng bị chặn và không bị chặn {#sec:dcfr-link-digits link=N16}

Chương này nghiên cứu mỗi lần một số. N16 hỏi điều gì đúng với hầu mọi số, tức là mọi số trừ một tập có độ đo $0$. Quyển đó gọi $\xi$ là xấp xỉ kém (@def:gkm-badly-approximable) nếu $q\lVert q\xi\rVert \geq c$ với một $c > 0$ nào đó và mọi $q \geq 1$. Với $\xi$ vô tỉ, điều này nói rằng $k(\xi) > 0$, nên theo @cor:dcfr-bounded, các thương riêng bị chặn. Mọi số có giá trị trong phổ Lagrange đều thuộc loại này, và theo @prop:gkm-badly-approximable, chúng tạo thành một tập có độ đo $0$.

Với hầu mọi $\xi$, trung bình nhân của các thương riêng có một giới hạn, và giới hạn này giống nhau cho mọi số ấy: hằng số Khinchin $2.6854\ldots$ (@thm:gkm-khinchin). Số $e$ không điển hình. Trung bình nhân của các thương riêng của nó tiến đến $\infty$, vì cứ ba thương riêng thì có một thương riêng tăng dần. Không ai biết $\pi$ có điển hình hay không.

Định lý Khinchin về bất đẳng thức $\lvert\xi - p/q\rvert < \psi(q)/q$ được chứng minh trong N16 bằng phép biến đổi Gauss (@thm:gkm-khinchin-approx). Chương 11 của quyển này chứng minh lại định lý đó bằng cách đếm các khoảng.
