(define (problem depots-problem)
  (:domain depots)

  (:objects
    crate1 crate2
    depot1
    hoist1
  )

  (:init
    (at crate1 depot1)
    (at crate2 depot1)

    (clear crate1)
    (clear crate2)

    (available hoist1)
  )

  (:goal
    (and
      (on crate1 crate2)
    )
  )


(:metric minimize (total-cost))

)