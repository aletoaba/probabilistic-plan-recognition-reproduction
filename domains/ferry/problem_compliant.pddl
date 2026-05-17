(define (problem ferry-problem)
  (:domain ferry)

  (:objects
    car1
    loc1 loc2
  )

  (:init
    (at car1 loc1)
    (ferry-at loc1)
  )

  (:goal
    (and
      (at car1 loc2)
    )
  )


(:metric minimize (total-cost))

)